import math
import re
import tomllib
from dataclasses import fields
from itertools import product
from pathlib import Path, PureWindowsPath

from .advanced_preprocessing import ADVANCED_KEYS, advanced_enabled, validate_advanced
from .partition_strategies import HYBRID_WEIGHTS, INFORMATION_TARGETS, STRATEGIES
from .registry import (CENTRAL_DEFAULTS, PLAINTEXT_PAIRED_ARMS, SECUREBOOST_ARM, SECUREBOOST_ARMS, SECUREBOOST_PAIRED_ARMS,
                       VERTICAL_ARMS, validate_arms)
from .specs import (CentralEstimatorSpec, CsvDatasetSpec, DatasetSpec, ExperimentProfile, PreparedDatasetSpec,
                    OptimizedPartitionSpec, RandomPartitionSpec, SearchEstimatorSpec, SplitSpec, TrainerSpec)


PARTY_COUNTS = (1, 2, 3, 5, 10)
PARTITION_UNITS = ("encoded_column", "raw_feature_group")


def check_keys(table, required, context, optional=()):
    if not isinstance(table, dict):
        raise ValueError(f"{context}: expected a table")
    missing = set(required) - table.keys()
    extra = table.keys() - set(required) - set(optional)
    if missing or extra:
        raise ValueError(f"{context}: missing {sorted(missing)}, unknown {sorted(extra)}")


def string_list(value, name):
    if not isinstance(value, list) or not value or not all(
        isinstance(item, str) and item.strip() for item in value
    ):
        raise ValueError(f"{name}: expected non-empty strings")
    if len(value) != len(set(value)):
        raise ValueError(f"{name}: duplicate entry")
    return tuple(value)


def positive_number(value, name):
    if type(value) not in (int, float) or not math.isfinite(value) or value <= 0:
        raise ValueError(f"{name}: expected a positive finite number")
    return float(value)


def parse_partitions(table, feature_count, can_expand=False):
    check_keys(table, ("parties", "label_holder", "strategy", "information_distribution"),
               "partition", ("partition_units", "target_weights", "semantic_groups", "hybrid_weights"))
    parties, holder = table["parties"], table["label_holder"]
    if type(parties) is not int or parties not in PARTY_COUNTS:
        raise ValueError("Invalid party count")
    if type(holder) is not int or not 0 <= holder < parties:
        raise ValueError("label_holder must be a zero-based party index")
    strategy, distribution = table["strategy"], table["information_distribution"]
    if strategy not in STRATEGIES or not isinstance(distribution, str) or distribution not in INFORMATION_TARGETS:
        raise ValueError("Unsupported partition strategy or information distribution")
    if strategy in ("RANDOM", "SEQUENTIAL", "SEMANTIC") and (
            distribution != "UNCONTROLLED" or table.get("target_weights")):
        raise ValueError(f"{strategy} requires UNCONTROLLED without explicit information weights")
    if strategy == "FEATURE_IMPORTANCE_BALANCING" and distribution not in ("UNCONTROLLED", "BALANCED"):
        raise ValueError("Balancing requires an even information target")
    if strategy == "FEATURE_IMPORTANCE_CONCENTRATION" and distribution == "BALANCED":
        raise ValueError("Concentration requires an uneven information target")
    units = string_list(table.get("partition_units", ["encoded_column"]), "partition_units")
    if set(units) - set(PARTITION_UNITS):
        raise ValueError("Unsupported partition unit")
    if parties > feature_count and (not can_expand or "raw_feature_group" in units):
        raise ValueError("Not enough assignment units for the requested party count")
    weights = table.get("target_weights", [])
    if (not isinstance(weights, list)
            or weights and (len(weights) != parties
                            or any(type(w) not in (int, float) or not math.isfinite(w) or w < 0 for w in weights)
                            or not math.isclose(sum(weights), 1.0, abs_tol=1e-9))):
        raise ValueError("Information weights must be nonnegative, sum to one and match the parties")
    if weights:
        evenly = max(weights) - min(weights) < 1e-3
        if (strategy == "FEATURE_IMPORTANCE_BALANCING" and not evenly
                or strategy == "FEATURE_IMPORTANCE_CONCENTRATION" and evenly):
            raise ValueError("Information weights contradict the partition strategy")
    groups = table.get("semantic_groups")
    if strategy == "SEMANTIC":
        if not isinstance(groups, dict) or not groups or any(not isinstance(g, str) or not g for g in groups.values()):
            raise ValueError("SEMANTIC requires a group name for every raw feature")
    elif groups is not None:
        raise ValueError("Semantic groups require the SEMANTIC strategy")
    hybrid = table.get("hybrid_weights")
    if hybrid is not None:
        if strategy != "HYBRID_OPTIMIZATION":
            raise ValueError("Hybrid weights require HYBRID_OPTIMIZATION")
        check_keys(hybrid, HYBRID_WEIGHTS, "partition.hybrid_weights")
        if (any(type(w) not in (int, float) or not math.isfinite(w) or w < 0 for w in hybrid.values())
                or not math.isclose(sum(hybrid.values()), 1.0, abs_tol=1e-9)):
            raise ValueError("Hybrid weights must be nonnegative and sum to one")
    if strategy == "RANDOM":
        return tuple(RandomPartitionSpec(parties, holder, unit) for unit in units)
    return tuple(OptimizedPartitionSpec(parties, holder, unit, strategy, distribution,
                                        tuple(weights), groups, hybrid) for unit in units)


def validate_semantic_partition(partition, features):
    if partition.strategy == "SEMANTIC":
        if set(partition.semantic_groups) != set(features):
            raise ValueError("SEMANTIC requires exactly one group for every model feature")
        if len(set(partition.semantic_groups.values())) < partition.parties:
            raise ValueError("Too few semantic groups for the requested party count")


def partition_matrix(table, features, can_expand):
    name = "partition_matrix"
    check_keys(table, ("party_counts", "strategies"), name,
               ("label_holder", "information_distributions", "partition_units", "semantic_groups", "hybrid_weights"))
    counts = table["party_counts"]
    if (not isinstance(counts, list) or not counts
            or any(type(count) is not int or count not in PARTY_COUNTS for count in counts)
            or len(set(counts)) != len(counts)):
        raise ValueError(f"{name}.party_counts: expected distinct values from {PARTY_COUNTS}")
    holder = table.get("label_holder", 0)
    if type(holder) is not int or holder < 0 or holder >= max(counts):
        raise ValueError(f"{name}.label_holder: expected a valid zero-based party index")
    strategies = string_list(table["strategies"], f"{name}.strategies")
    targets = string_list(table.get("information_distributions", ["UNCONTROLLED"]),
                          f"{name}.information_distributions")
    units = string_list(table.get("partition_units", ["encoded_column"]), f"{name}.partition_units")
    for axis, values, allowed in (("strategies", strategies, STRATEGIES),
                                  ("information_distributions", targets, INFORMATION_TARGETS),
                                  ("partition_units", units, PARTITION_UNITS)):
        unknown = set(values) - set(allowed)
        if unknown:
            raise ValueError(f"{name}.{axis}: unsupported values {sorted(unknown)}")
    partitions, excluded = [], []
    for count, strategy, target, unit in product(counts, strategies, targets, units):
        settings = {"parties": count, "label_holder": holder, "strategy": strategy,
                    "information_distribution": target, "partition_units": [unit]}
        if strategy == "SEMANTIC":
            settings["semantic_groups"] = table.get("semantic_groups")
        if strategy == "HYBRID_OPTIMIZATION":
            settings["hybrid_weights"] = table.get("hybrid_weights")
        try:
            partition, = parse_partitions(settings, len(features), can_expand)
            validate_semantic_partition(partition, features)
        except ValueError as exc:
            excluded.append(f"{strategy}/{target}/{unit}/{count} parties: {exc}")
        else:
            partitions.append(partition)
    if not partitions:
        raise ValueError(f"{name}: no compatible partitions. {excluded[0]}")
    return tuple(partitions), tuple(excluded)


def parse_profile(raw):
    check_keys(raw, ("schema_version", "dataset", "split", "trainer", "repeats"), "profile",
               ("partition", "partition_matrix"))
    if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
        raise ValueError("Unsupported profile schema")
    for name, spec in (("dataset", DatasetSpec), ("split", SplitSpec)):
        optional = ("preprocessing", "csv") if name == "dataset" else ()
        check_keys(raw[name], [f.name for f in fields(spec)], name, optional)

    data = raw["dataset"].copy()
    for key in ("id", "version", "filename", "sha256", "id_column", "target"):
        if key == "id_column" and data[key] in (None, "") and "csv" in data:
            data[key] = None
            continue
        if not isinstance(data[key], str) or not data[key].strip():
            raise ValueError(f"dataset.{key}: expected non-empty string")
    filename = data["filename"]
    if PureWindowsPath(filename).name != filename or filename in (".", ".."):
        raise ValueError("dataset.filename must be a filename relative to --data-root")
    if not re.fullmatch("[0-9a-f]{64}", data["sha256"]):
        raise ValueError("dataset.sha256: expected a lowercase SHA-256 digest")
    for key in ("classes", "features"):
        data[key] = string_list(data[key], f"dataset.{key}")
    columns = (data["id_column"], data["target"], *data["features"])
    if len(columns) != len(set(columns)) or len(data["classes"]) < 2:
        raise ValueError("Dataset requires distinct columns and at least two classes")
    dataset_type = DatasetSpec
    if "preprocessing" in data:
        data["preprocessing"] = parse_preprocessing(data["preprocessing"], data["features"])
        dataset_type = PreparedDatasetSpec
    if "csv" in data:
        csv = data["csv"]
        check_keys(csv, (), "dataset.csv", ("delimiter", "ignored_columns", "group_column",
                                             "time_column", "test_filename", "test_sha256"))
        delimiter = csv.get("delimiter", ",")
        if delimiter not in (",", ";", "\t"):
            raise ValueError("Unsupported CSV delimiter")
        ignored = csv.get("ignored_columns", [])
        if not isinstance(ignored, list) or (ignored and set(string_list(ignored, "ignored_columns")).intersection(columns)):
            raise ValueError("Ignored CSV columns must be distinct from model inputs, ID and target")
        if "group_column" in csv and csv["group_column"] not in ignored:
            raise ValueError("The group column must be listed in ignored_columns")
        if "time_column" in csv and csv["time_column"] not in data["features"]:
            raise ValueError("The time column must be a numeric feature")
        if "test_filename" in csv or "test_sha256" in csv:
            filename, checksum = csv.get("test_filename"), csv.get("test_sha256")
            if (not isinstance(filename, str) or filename in ("", ".", "..", data["filename"])
                    or PureWindowsPath(filename).name != filename
                    or not isinstance(checksum, str) or not re.fullmatch("[0-9a-f]{64}", checksum)):
                raise ValueError("Official test data requires a distinct filename and a lowercase SHA-256 digest")
        data["csv"] = {**csv, "delimiter": delimiter, "ignored_columns": ignored}
        data.setdefault("preprocessing", parse_preprocessing({}, data["features"]))
        dataset_type = CsvDatasetSpec

    split = raw["split"].copy()
    strategy = split["strategy"]
    split["selection_fraction"] = positive_number(split["selection_fraction"], "selection_fraction")
    if strategy == "official":
        if type(split["test_fraction"]) not in (int, float) or split["test_fraction"] != 0:
            raise ValueError("The official test split uses the full test file and requires test_fraction = 0")
    else:
        split["test_fraction"] = positive_number(split["test_fraction"], "test_fraction")
    required_field = {"grouped": "group_column", "chronological": "time_column", "official": "test_filename"}
    if strategy not in ("stratified", *required_field):
        raise ValueError("Unsupported split strategy")
    if strategy in required_field and required_field[strategy] not in data.get("csv", {}):
        raise ValueError(f"{strategy} split requires dataset.csv.{required_field[strategy]}")
    if "test_filename" in data.get("csv", {}) and strategy != "official":
        raise ValueError("The supplied test file requires the official split")
    if split["test_fraction"] + split["selection_fraction"] >= 1:
        raise ValueError("Expected a positive fit fraction")
    if type(split["inner_folds"]) is not int or split["inner_folds"] < 2:
        raise ValueError("inner_folds must be an integer >= 2")

    check_keys(raw["trainer"], ("family",), "trainer", ("arm", "arms", "C", "max_iter", "parameters", "candidates"))
    trainer = raw["trainer"].copy()
    if ("arm" in trainer) == ("arms" in trainer):
        raise ValueError("Select exactly one of trainer.arm and trainer.arms")
    arms = string_list(trainer.pop("arms") if "arms" in trainer else [trainer.pop("arm")], "trainer arms")
    validate_arms(trainer["family"], arms)
    trainer["arm"] = arms[0]
    matrix = "partition_matrix" in raw
    if matrix and "partition" in raw:
        raise ValueError("Select exactly one of partition and partition_matrix")
    if (matrix or "partition" in raw) != any(arm != "central" for arm in arms):
        raise ValueError("A partition is required exactly when local arms are selected")
    preparation = data.get("preprocessing")
    if advanced_enabled(preparation) and any(arm != "central" for arm in arms):
        raise ValueError("Advanced preprocessing is currently supported only for central training")
    if trainer["family"] == "linear_svm" and (preparation or {}).get("class_imbalance", "none") != "none":
        raise ValueError("Resampling with calibrated linear SVM is not supported yet")
    can_expand = bool(preparation and preparation["encoding"] == "onehot" and preparation["categorical"])
    excluded = ()
    if matrix:
        partitions, excluded = partition_matrix(raw["partition_matrix"], data["features"], can_expand)
    else:
        partitions = parse_partitions(raw["partition"], len(data["features"]), can_expand) if "partition" in raw else ()
        for partition in partitions:
            validate_semantic_partition(partition, data["features"])
    trainer_partitions = partitions
    two_party = SECUREBOOST_ARMS if trainer["family"] == "xgboost" else (
        VERTICAL_ARMS if trainer["family"] == "logistic" else ())
    if matrix and set(arms).intersection(two_party):
        trainer_partitions = tuple(p for p in partitions if p.parties == 2)
        if not trainer_partitions:
            raise ValueError("The requested common vertical training arms require a two-party matrix entry")
        excluded += tuple(f"{p.strategy}/{p.information_distribution}/{p.unit}/{p.parties} parties: "
                          "common vertical arms require two parties"
                          for p in partitions if p.parties != 2)
    trainer_spec = parse_trainer(trainer, arms, data["classes"], trainer_partitions)
    repeats = raw["repeats"]
    if not isinstance(repeats, list) or not repeats or not all(
        type(seed) is int and 0 <= seed < 2**32 for seed in repeats
    ) or len(repeats) != len(set(repeats)):
        raise ValueError("repeats: expected distinct unsigned 32-bit integers")
    return ExperimentProfile(dataset_type(**data), SplitSpec(**split), trainer_spec,
                             tuple(repeats), arms[1:], partitions, excluded)


def parse_trainer(trainer, arms, classes, partitions):
    family = trainer["family"]
    if set(arms).intersection(SECUREBOOST_ARMS):
        if len(classes) != 2 or any(partition.parties != 2 for partition in partitions):
            raise ValueError("FATE SecureBoost currently requires two classes and two parties")
        if SECUREBOOST_ARM in arms and "candidates" in trainer:
            raise ValueError("Use secureboost_transfer or secureboost_hpo for candidate comparisons")
        if set(arms).intersection(SECUREBOOST_PAIRED_ARMS) and "candidates" not in trainer:
            raise ValueError("SecureBoost transfer and HPO require a list of central candidates")
    if family != "logistic":
        check_keys(trainer, ("family", "arm"), "trainer", ("parameters", "candidates"))
        defaults = CENTRAL_DEFAULTS[family]
        parameters = estimator_parameters(defaults, trainer.get("parameters", {}), "trainer.parameters")
        if set(arms).intersection(PLAINTEXT_PAIRED_ARMS) and "candidates" not in trainer:
            raise ValueError("Transfer and vertical HPO require a list of central candidates")
        if "vertical_plaintext" in arms and "candidates" in trainer:
            raise ValueError("Plaintext control requires fixed model parameters")
        if "candidates" not in trainer:
            return CentralEstimatorSpec(family, trainer["arm"], parameters)
        choices = trainer["candidates"]
        if not isinstance(choices, list) or not choices:
            raise ValueError("trainer.candidates: expected a nonempty ordered list of tables")
        candidates = tuple(estimator_parameters(parameters, choice, f"trainer.candidates[{i}]")
                           for i, choice in enumerate(choices))
        if len({tuple(sorted(choice.items())) for choice in candidates}) != len(candidates):
            raise ValueError("trainer.candidates: duplicate resolved parameter set")
        return SearchEstimatorSpec(family, trainer["arm"], parameters, candidates)

    check_keys(trainer, ("family", "arm", "C", "max_iter"), "logistic trainer")
    regularization = trainer["C"]
    if isinstance(regularization, list):
        candidates = tuple(positive_number(value, "trainer.C") for value in regularization)
        if not candidates or len(candidates) != len(set(candidates)):
            raise ValueError("trainer.C: expected a nonempty ordered list of distinct candidates")
        trainer["C"] = candidates
    else:
        trainer["C"] = positive_number(regularization, "trainer.C")
    if type(trainer["max_iter"]) is not int or trainer["max_iter"] < 1:
        raise ValueError("trainer.max_iter must be a positive integer")
    if set(VERTICAL_ARMS).intersection(arms):
        if len(classes) != 2 or any(p.parties != 2 for p in partitions):
            raise ValueError("Plaintext control requires binary classification and two parties")
        if set(PLAINTEXT_PAIRED_ARMS).intersection(arms) and not isinstance(trainer["C"], tuple):
            raise ValueError("Transfer and vertical HPO require a list of central candidates")
        if "vertical_plaintext" in arms and isinstance(trainer["C"], tuple):
            raise ValueError("Plaintext control requires a fixed C")
    return TrainerSpec(**trainer)


def estimator_parameters(defaults, overrides, context):
    check_keys(overrides, (), context, defaults)
    parameters = {**defaults, **overrides}
    for key, value in parameters.items():
        if type(defaults[key]) is int and (type(value) is not int or value < 1):
            raise ValueError(f"{context}.{key}: expected a positive integer")
        if type(defaults[key]) is float:
            parameters[key] = positive_number(value, f"{context}.{key}")
    return parameters


def load_profile(path: Path) -> ExperimentProfile:
    with path.open("rb") as stream:
        return parse_profile(tomllib.load(stream))


def parse_preprocessing(table, features):
    methods = {
        "numeric_imputation": ("mean", "median", "constant"),
        "categorical_imputation": ("most_frequent", "constant"),
        "scaling": ("standard", "minmax", "robust", "none"),
        "encoding": ("onehot", "ordinal"),
    }
    check_keys(table, (), "preprocessing", (*methods, "categorical", "missing_tokens",
                                          "numeric_fill", "categorical_fill", "categories",
                                          "onehot_min_frequency", *ADVANCED_KEYS))
    settings = table.copy()
    for name, choices in methods.items():
        settings.setdefault(name, choices[0])
        if settings[name] not in choices:
            raise ValueError(f"preprocessing.{name}: expected one of {choices}")
    categorical = settings.setdefault("categorical", [])
    if categorical:
        string_list(categorical, "preprocessing.categorical")
    if not isinstance(categorical, list) or set(categorical) - set(features):
        raise ValueError("preprocessing.categorical: expected declared raw features")
    missing = settings.setdefault("missing_tokens", [""])
    if not isinstance(missing, list) or not all(isinstance(item, str) for item in missing):
        raise ValueError("preprocessing.missing_tokens: expected strings")
    numeric_fill = settings.setdefault("numeric_fill", 0)
    if type(numeric_fill) not in (int, float) or not math.isfinite(numeric_fill):
        raise ValueError("preprocessing.numeric_fill: expected a finite number")
    if not isinstance(settings.setdefault("categorical_fill", "<missing>"), str):
        raise ValueError("preprocessing.categorical_fill: expected a string")
    minimum = settings.get("onehot_min_frequency")
    if minimum is not None and (settings["encoding"] != "onehot" or type(minimum) is not int or minimum < 2):
        raise ValueError("onehot_min_frequency requires One-Hot encoding and an integer >= 2")
    categories = settings.setdefault("categories", {})
    expected = categorical if settings["encoding"] == "ordinal" else ()
    check_keys(categories, expected, "preprocessing.categories")
    for feature, order in categories.items():
        string_list(order, f"preprocessing.categories.{feature}")
    validate_advanced(settings)
    return settings
