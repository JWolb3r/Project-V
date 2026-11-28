from collections import Counter
from dataclasses import asdict
from importlib.metadata import version

from sklearn.model_selection import StratifiedKFold, train_test_split

from .artifacts import digest, read_json, write_json


def derive_seeds(repeat):
    names = ("row_split", "selection_split", "partition", "inner_folds", "hpo", "model")
    return {name: int(digest([repeat, name])[:8], 16) for name in names}


def split_identity(dataset, spec, seeds):
    return {
        "version": 1, "dataset_id": dataset.spec.id, "dataset_version": dataset.spec.version,
        "data_sha256": dataset.spec.sha256, "classes": list(dataset.spec.classes),
        "id_column": dataset.spec.id_column, "target": dataset.spec.target,
        "split": asdict(spec), "seeds": seeds,
        "libraries": {name: version(name) for name in ("numpy", "scikit-learn")},
    }


def make_split(dataset, spec, seeds):
    development, test = train_test_split(
        dataset.X.index.to_list(), test_size=spec.test_fraction,
        stratify=dataset.y, random_state=seeds["row_split"],
    )
    fit, selection = train_test_split(
        development, test_size=spec.selection_fraction / (1 - spec.test_fraction),
        stratify=dataset.y.loc[development], random_state=seeds["selection_split"],
    )
    if dataset.y.loc[fit].value_counts().min() < spec.inner_folds:
        raise ValueError("Insufficient fit examples per class for stratified inner folds")
    kfold = StratifiedKFold(spec.inner_folds, shuffle=True, random_state=seeds["inner_folds"])
    folds = [
        {"fit": [fit[i] for i in train], "validation": [fit[i] for i in valid]}
        for train, valid in kfold.split(fit, dataset.y.loc[fit])
    ]
    parts = {"fit": fit, "selection": selection, "test": test, "folds": folds}
    return {"identity": split_identity(dataset, spec, seeds), "parts": parts, "ids_sha256": digest(parts)}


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

    check_partition([parts["fit"], parts["selection"], parts["test"]], dataset.X.index)
    if len(parts["folds"]) != spec.inner_folds:
        raise ValueError("Incorrect inner fold count")
    for fold in parts["folds"]:
        check_partition([fold["fit"], fold["validation"]], parts["fit"])
    check_partition([fold["validation"] for fold in parts["folds"]], parts["fit"])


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
