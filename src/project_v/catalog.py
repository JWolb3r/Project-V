"""Resolve catalog selections to the same profile used by the manifest planner."""

import tomllib
from pathlib import PureWindowsPath

from .config import check_keys, parse_profile
from .preprocessing_settings import column_settings
from .partition_strategies import INFORMATION_TARGETS, STRATEGIES
from .registry import CENTRAL_DEFAULTS, PAIRED_ARMS, SEARCH_DEFAULTS, TRAINERS


def dataset_names(profiles):
    directory = profiles / "datasets"
    if not directory.is_dir():
        raise ValueError(f"Dataset catalog not found: {directory}")
    return sorted(path.stem for path in directory.glob("*.toml"))


def select_profile(args):
    if args.dataset not in dataset_names(args.profiles):
        raise ValueError(f"Unknown dataset: {args.dataset}. See 'catalog'.")
    with (args.profiles / "datasets" / f"{args.dataset}.toml").open("rb") as stream:
        entry = tomllib.load(stream)
    check_keys(entry, ("dataset", "data_directory"), "catalog entry", ("split", "semantic_groups"))
    dataset = entry["dataset"]
    if not isinstance(dataset, dict) or dataset.get("id") != args.dataset:
        raise ValueError("Dataset ID must match its catalog filename")
    overrides = {name: getattr(args, name) for name in (
        "numeric_imputation", "categorical_imputation", "scaling", "encoding",
        "outlier_iqr_factor", "outlier_method", "feature_selection_k", "pca_components", "class_imbalance",
    ) if getattr(args, name, None) is not None}
    parameters = {
        "n_estimators": args.n_estimators, "max_depth": args.max_depth,
        "learning_rate": args.learning_rate, "hidden_width": args.hidden_width,
        "alpha": args.alpha, "var_smoothing": args.var_smoothing,
        "n_neighbors": args.n_neighbors, "p": args.distance_p,
        "max_iter": args.max_iter,
    }
    parameters = {key: value for key, value in parameters.items() if value is not None}
    if overrides:
        preparation = dataset.setdefault("preprocessing", {})
        preparation.update(overrides)
        if overrides.get("outlier_method") == "none":
            if "outlier_iqr_factor" not in overrides:
                preparation.pop("outlier_iqr_factor", None)
        elif "outlier_iqr_factor" in overrides and "outlier_method" not in overrides:
            preparation["outlier_method"] = "iqr"
        if "encoding" in overrides:
            if "categories" in preparation:
                preparation["categories"] = {column: order for column, order in preparation["categories"].items()
                                             if column_settings(preparation, column)["encoding"] == "ordinal"}
            if not any(column_settings(preparation, column)["encoding"] == "onehot"
                       for column in preparation.get("categorical", [])) and overrides["encoding"] == "ordinal":
                preparation.pop("onehot_min_frequency", None)
    directory = entry["data_directory"]
    if (not isinstance(directory, str) or directory in ("", ".", "..")
            or PureWindowsPath(directory).name != directory):
        raise ValueError("data_directory must be a folder name relative to --data-root")

    arms = args.arm or ["central"]
    paired = bool(set(arms).intersection(PAIRED_ARMS))
    regularization = args.regularization
    if regularization is None:
        regularization = [0.01, 0.1, 1.0, 10.0] if paired or args.search else [1.0]
    raw = {
        "schema_version": 1,
        "dataset": dataset,
        "repeats": args.seed or [42],
        "split": entry.get("split", {"strategy": "stratified", "selection_fraction": 0.2,
                                   "test_fraction": 0.2, "inner_folds": 3}),
        "trainer": {"family": args.family, "arms": arms},
    }
    if args.family == "logistic":
        if args.search and args.regularization is not None and len(regularization) < 2:
            raise ValueError("--search with --C requires at least two candidates")
        if set(parameters) - {"max_iter"}:
            raise ValueError("Logistic regression supports --C and --max-iter")
        raw["trainer"].update(C=regularization if paired or len(regularization) > 1 else regularization[0],
                              max_iter=500 if args.max_iter is None else args.max_iter)
    elif args.family in CENTRAL_DEFAULTS:
        if args.regularization is not None:
            if args.family != "linear_svm" or len(args.regularization) != 1:
                raise ValueError("--C requires logistic regression or one fixed value for linear SVM")
            parameters["C"] = args.regularization[0]
        supported = set(CENTRAL_DEFAULTS[args.family])
        if set(parameters) - supported:
            raise ValueError(f"Parameters not supported by {args.family}: {sorted(set(parameters) - supported)}")
        raw["trainer"]["parameters"] = parameters
        if args.search or paired:
            key, values = SEARCH_DEFAULTS[args.family]
            if key in parameters:
                raise ValueError(f"--search varies {key}; specify a custom candidate list in a profile")
            raw["trainer"]["candidates"] = [{key: value} for value in values]
    if any(arm != "central" for arm in arms):
        raw["partition"] = {
            "parties": 2 if args.parties is None else args.parties,
            "label_holder": 0 if args.label_holder is None else args.label_holder,
            "strategy": args.strategy or "RANDOM",
            "information_distribution": args.information_distribution or "UNCONTROLLED",
            "partition_units": args.partition_unit or ["encoded_column"],
        }
        if args.target_weights is not None:
            raw["partition"]["target_weights"] = args.target_weights
        if args.strategy == "SEMANTIC":
            raw["partition"]["semantic_groups"] = entry.get("semantic_groups")
    elif any(value is not None for value in (args.parties, args.label_holder, args.strategy,
                                             args.information_distribution, args.partition_unit,
                                             args.target_weights)):
        raise ValueError("Partition options require a partitioned training arm")
    return parse_profile(raw), args.data_root / directory


def describe_catalog(profiles):
    lines = ["Datasets:", *dataset_names(profiles), "", "Training families and arms:"]
    for family, (_, arms) in sorted(TRAINERS.items()):
        lines.append(f"{family}\t{', '.join(arms)}")
    lines.extend(("", "Partition strategies:", *STRATEGIES, "", "Information targets:", *INFORMATION_TARGETS))
    return "\n".join(lines)
