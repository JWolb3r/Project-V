def _aligned_rows(table, ids):
    if not table.index.is_unique or len(ids) != len(set(ids)):
        raise ValueError("Duplicate sample ID in row selection")
    missing = set(ids).difference(table.index)
    if missing:
        raise ValueError(f"Unknown sample ID: {min(missing)}")
    return table.loc[list(ids)]


def feature_rows(dataset, ids):
    return _aligned_rows(dataset.X, ids)


def labels_for(dataset, ids):
    return _aligned_rows(dataset.y, ids)


def training_rows(dataset, ids):
    return feature_rows(dataset, ids), labels_for(dataset, ids)
