import math
import re
import tomllib
from dataclasses import fields
from pathlib import Path, PureWindowsPath

from .registry import PAIRED_ARMS, VERTICAL_ARMS, validate_arms
from .specs import DatasetSpec, ExperimentProfile, RandomPartitionSpec, SplitSpec, TrainerSpec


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


def parse_partitions(table, feature_count):
    check_keys(table, ("parties", "label_holder", "strategy", "information_distribution"),
               "partition", ("partition_units",))
    parties, holder = table["parties"], table["label_holder"]
    if type(parties) is not int or parties not in (1, 2, 3, 5, 10) or parties > feature_count:
        raise ValueError("Invalid party count for this numeric dataset")
    if type(holder) is not int or not 0 <= holder < parties:
        raise ValueError("label_holder must be a zero-based party index")
    if (table["strategy"], table["information_distribution"]) != ("RANDOM", "UNCONTROLLED"):
        raise ValueError("Development profiles support RANDOM with UNCONTROLLED")
    units = string_list(table.get("partition_units", ["encoded_column"]), "partition_units")
    if set(units) - {"encoded_column", "raw_feature_group"}:
        raise ValueError("Unsupported partition unit")
    return tuple(RandomPartitionSpec(parties, holder, unit) for unit in units)


def parse_profile(raw):
    check_keys(raw, ("schema_version", "dataset", "split", "trainer", "repeats"), "profile", ("partition",))
    if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
        raise ValueError("Unsupported profile schema")
    for name, spec in (("dataset", DatasetSpec), ("split", SplitSpec)):
        check_keys(raw[name], [f.name for f in fields(spec)], name)

    data = raw["dataset"].copy()
    for key in ("id", "version", "filename", "sha256", "id_column", "target"):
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

    split = raw["split"].copy()
    for key in ("test_fraction", "selection_fraction"):
        split[key] = positive_number(split[key], key)
    if split["strategy"] != "stratified" or split["test_fraction"] + split["selection_fraction"] >= 1:
        raise ValueError("Expected a stratified split with a positive fit fraction")
    if type(split["inner_folds"]) is not int or split["inner_folds"] < 2:
        raise ValueError("inner_folds must be an integer >= 2")

    check_keys(raw["trainer"], ("family", "C", "max_iter"), "trainer", ("arm", "arms"))
    trainer = raw["trainer"].copy()
    if ("arm" in trainer) == ("arms" in trainer):
        raise ValueError("Select exactly one of trainer.arm and trainer.arms")
    arms = string_list(trainer.pop("arms") if "arms" in trainer else [trainer.pop("arm")], "trainer arms")
    validate_arms(trainer["family"], arms)
    trainer["arm"] = arms[0]
    if ("partition" in raw) != any(arm != "central" for arm in arms):
        raise ValueError("A partition is required exactly when local arms are selected")
    partitions = parse_partitions(raw["partition"], len(data["features"])) if "partition" in raw else ()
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
        if len(data["classes"]) != 2 or any(p.parties != 2 for p in partitions):
            raise ValueError("Plaintext control requires binary classification and two parties")
        if set(PAIRED_ARMS).intersection(arms) and not isinstance(trainer["C"], tuple):
            raise ValueError("Transfer and vertical HPO require a list of central candidates")
        if "vertical_plaintext" in arms and isinstance(trainer["C"], tuple):
            raise ValueError("Plaintext control requires a fixed C")
    repeats = raw["repeats"]
    if not isinstance(repeats, list) or not repeats or not all(
        type(seed) is int and 0 <= seed < 2**32 for seed in repeats
    ) or len(repeats) != len(set(repeats)):
        raise ValueError("repeats: expected distinct unsigned 32-bit integers")
    return ExperimentProfile(DatasetSpec(**data), SplitSpec(**split), TrainerSpec(**trainer),
                             tuple(repeats), arms[1:], partitions)


def load_profile(path: Path) -> ExperimentProfile:
    with path.open("rb") as stream:
        return parse_profile(tomllib.load(stream))
