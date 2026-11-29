from collections import Counter
from dataclasses import asdict
from importlib.metadata import version
import math

from sklearn.model_selection import (GroupShuffleSplit, StratifiedGroupKFold, StratifiedKFold,
                                     TimeSeriesSplit, train_test_split)

from .artifacts import digest, read_json, write_json


def derive_seeds(repeat):
    names = ("row_split", "selection_split", "partition", "inner_folds", "hpo", "model")
    return {name: int(digest([repeat, name])[:8], 16) for name in names}


def split_identity(dataset, spec, seeds):
    identity = {
        "version": 1, "dataset_id": dataset.spec.id, "dataset_version": dataset.spec.version,
        "data_sha256": dataset.spec.sha256, "classes": list(dataset.spec.classes),
        "id_column": dataset.spec.id_column, "target": dataset.spec.target,
        "split": asdict(spec), "seeds": seeds,
        "libraries": {name: version(name) for name in ("numpy", "scikit-learn")},
    }
    if spec.strategy != "stratified":
        keys = ("group_column", "time_column", "test_filename", "test_sha256")
        identity["split_inputs"] = {key: dataset.spec.csv[key] for key in keys if key in dataset.spec.csv}
    return identity


def make_split(dataset, spec, seeds):
    if spec.strategy == "chronological":
        parts = chronological_parts(dataset, spec)
    else:
        parts = shuffled_parts(dataset, spec, seeds)
    return {"identity": split_identity(dataset, spec, seeds), "parts": parts, "ids_sha256": digest(parts)}


def chronological_parts(dataset, spec):
    times = dataset.times.sort_values(kind="stable")
    finish_fit = math.floor(len(times) * (1 - spec.selection_fraction - spec.test_fraction))
    finish_selection = math.floor(len(times) * (1 - spec.test_fraction))
    first_selection, first_test = times.iloc[finish_fit], times.iloc[finish_selection]
    fit_times = times[times < first_selection]
    if first_selection >= first_test or fit_times.empty:
        raise ValueError("Not enough distinct timestamps for the outer split")
    unique = fit_times.unique()
    kfold = TimeSeriesSplit(spec.inner_folds)
    folds = [{"fit": fit_times.index[fit_times.isin(unique[train])].tolist(),
              "validation": fit_times.index[fit_times.isin(unique[valid])].tolist()}
             for train, valid in kfold.split(unique)]
    return {"fit": fit_times.index.tolist(), "test": times.index[times >= first_test].tolist(),
            "selection": times.index[(times >= first_selection) & (times < first_test)].tolist(),
            "folds": folds}


def shuffled_parts(dataset, spec, seeds):
    ids = dataset.X.index.tolist()
    grouped = spec.strategy == "grouped"
    if spec.strategy == "official":
        test = list(dataset.official_test)
        development = dataset.X.index.difference(test, sort=False).tolist()
    elif grouped:
        development, test = split_groups(dataset, ids, spec.test_fraction, seeds["row_split"])
    else:
        development, test = train_test_split(ids, test_size=spec.test_fraction, stratify=dataset.y,
                                             random_state=seeds["row_split"])
    fraction = spec.selection_fraction / (1 - spec.test_fraction)
    if grouped:
        fit, selection = split_groups(dataset, development, fraction, seeds["selection_split"])
    else:
        fit, selection = train_test_split(development, test_size=fraction, stratify=dataset.y.loc[development],
                                          random_state=seeds["selection_split"])
    if dataset.y.loc[fit].value_counts().min() < spec.inner_folds:
        raise ValueError("Insufficient fit examples per class for stratified inner folds")
    splitter = StratifiedGroupKFold if grouped else StratifiedKFold
    kfold = splitter(spec.inner_folds, shuffle=True, random_state=seeds["inner_folds"])
    groups = dataset.groups.loc[fit] if grouped else None
    folds = [
        {"fit": [fit[i] for i in train], "validation": [fit[i] for i in valid]}
        for train, valid in kfold.split(fit, dataset.y.loc[fit], groups)
    ]
    return {"fit": fit, "selection": selection, "test": test, "folds": folds}


def split_groups(dataset, ids, fraction, seed):
    splitter = GroupShuffleSplit(n_splits=1, test_size=fraction, random_state=seed)
    train, test = next(splitter.split(ids, groups=dataset.groups.loc[ids]))
    return [ids[i] for i in train], [ids[i] for i in test]


def validate_split(split, dataset, spec, seeds):
    if split["identity"] != split_identity(dataset, spec, seeds):
        raise ValueError("Split identity mismatch")
    parts = split["parts"]
    if digest(parts) != split["ids_sha256"]:
        raise ValueError("Split ID digest mismatch")

    def check_partition(groups, universe):
        combined = [identifier for group in groups for identifier in group]
        if Counter(combined) != Counter(universe):
            raise ValueError("Split IDs must cover the requested rows exactly once")
        for group in groups:
            if set(dataset.y.loc[group]) != set(dataset.spec.classes):
                raise ValueError("A class is missing from a split")

    outer = [parts["fit"], parts["selection"], parts["test"]]
    check_partition(outer, dataset.X.index)
    if spec.strategy == "official" and parts["test"] != list(dataset.official_test):
        raise ValueError("The run must use every official test row in file order")
    if len(parts["folds"]) != spec.inner_folds:
        raise ValueError("Incorrect inner fold count")
    if spec.strategy == "grouped":
        check_group_isolation(dataset, outer)
    if spec.strategy == "chronological":
        check_time_order(dataset, outer)
        for fold in parts["folds"]:
            train, valid = fold["fit"], fold["validation"]
            if (not train or not valid or len(set(train + valid)) != len(train) + len(valid)
                    or not set(train + valid).issubset(parts["fit"])):
                raise ValueError("Invalid chronological fold rows")
            if any(set(dataset.y.loc[group]) != set(dataset.spec.classes) for group in (train, valid)):
                raise ValueError("A class is missing from a chronological fold")
            check_time_order(dataset, [train, valid])
        return
    for fold in parts["folds"]:
        check_partition([fold["fit"], fold["validation"]], parts["fit"])
        if spec.strategy == "grouped":
            check_group_isolation(dataset, [fold["fit"], fold["validation"]])
    check_partition([fold["validation"] for fold in parts["folds"]], parts["fit"])


def check_group_isolation(dataset, partitions):
    groups = [set(dataset.groups.loc[part]) for part in partitions]
    if sum(map(len, groups)) != len(set.union(*groups)):
        raise ValueError("Group IDs cross a split boundary")


def check_time_order(dataset, partitions):
    times = [dataset.times.loc[part] for part in partitions]
    if any(left.max() >= right.min() for left, right in zip(times, times[1:])):
        raise ValueError("Time values overlap or cross a split boundary")


def get_or_create_split(dataset, spec, seeds, store):
    key = digest(split_identity(dataset, spec, seeds))
    path = store / "splits" / f"{key}.json"
    if path.exists():
        split = read_json(path)
    else:
        split = make_split(dataset, spec, seeds)
        validate_split(split, dataset, spec, seeds)
        write_json(path, split)
        return split
    validate_split(split, dataset, spec, seeds)
    return split
