import csv
import hashlib
import io
from dataclasses import dataclass

import numpy as np
import pandas as pd

from .artifacts import file_hash
from .specs import CsvDatasetSpec, DatasetSpec


@dataclass
class Dataset:
    spec: DatasetSpec
    X: pd.DataFrame
    y: pd.Series
    groups: pd.Series | None = None
    times: pd.Series | None = None
    official_test: tuple[str, ...] = ()


def load_dataset(spec, data_root):
    path = data_root / spec.filename
    if isinstance(spec, CsvDatasetSpec):
        if "test_filename" not in spec.csv:
            return load_tabular_csv(spec, path, spec.sha256)
        train = load_tabular_csv(spec, path, spec.sha256, "train")
        test = load_tabular_csv(spec, data_root / spec.csv["test_filename"], spec.csv["test_sha256"], "test")
        return Dataset(spec, pd.concat([train.X, test.X]), pd.concat([train.y, test.y]),
                       official_test=tuple(test.X.index))
    raw = path.read_bytes()
    if hashlib.sha256(raw).hexdigest() != spec.sha256:
        raise ValueError(f"Dataset SHA-256 mismatch: {path}")
    reader = csv.reader(io.StringIO(raw.decode("utf-8-sig"), newline=""), strict=True)
    header = next(reader, [])
    # The Wisconsin snapshot has a trailing delimiter only in its header.
    if spec.id == "breast-cancer-wisconsin" and header[-1:] == [""]:
        header.pop()
    columns = (spec.id_column, *spec.features, spec.target)
    if len(header) != len(columns) or set(header) != set(columns):
        raise ValueError(f"Dataset columns differ: expected {columns}, found {header}")
    rows = []
    for row in reader:
        if len(row) != len(header):
            raise ValueError(f"CSV line {reader.line_num}: expected {len(header)} fields")
        rows.append(row)
    frame = pd.DataFrame(rows, columns=header, dtype=str)
    ids = frame.pop(spec.id_column)
    if ids.str.strip().eq("").any() or ids.duplicated().any():
        raise ValueError("Missing or duplicate sample ID")
    frame.index = pd.Index(ids, name="sample_id")
    labels = frame.pop(spec.target)
    if set(labels) != set(spec.classes):
        raise ValueError("Dataset labels differ from declared classes")
    features = frame.loc[:, list(spec.features)]
    settings = getattr(spec, "preprocessing", None)
    if settings is None:
        features = features.apply(pd.to_numeric, errors="raise").astype(float)
        if not np.isfinite(features.to_numpy()).all():
            raise ValueError("Expected finite numeric features")
    else:
        categorical = set(settings["categorical"])
        missing = set(settings["missing_tokens"])
        for column in features:
            values = features[column].str.strip()
            values = values.mask(values.isin(missing), np.nan)
            if column not in categorical:
                values = pd.to_numeric(values, errors="raise").astype(float)
                if np.isinf(values.to_numpy()).any():
                    raise ValueError(f"Unexpected infinite value in {column}")
            features[column] = values
    return Dataset(spec, features, labels)


def load_tabular_csv(spec, path, checksum, source=None):
    if file_hash(path) != checksum:
        raise ValueError(f"Dataset SHA-256 mismatch: {path}")
    delimiter = spec.csv["delimiter"]
    id_columns = [spec.id_column] if spec.id_column is not None else []
    columns = [*id_columns, spec.target, *spec.features]
    expected = [*columns, *spec.csv["ignored_columns"]]
    with path.open(encoding="utf-8-sig", newline="") as stream:
        header = next(csv.reader(stream, delimiter=delimiter, strict=True), [])
    if len(header) != len(expected) or set(header) != set(expected):
        raise ValueError(f"Unexpected CSV columns in {path}")
    categorical = spec.preprocessing["categorical"]
    numeric = set(spec.features) - set(categorical)
    types = dict.fromkeys(numeric, float)
    types.update(dict.fromkeys([*id_columns, spec.target, *categorical], str))
    group_column = spec.csv.get("group_column")
    if group_column is not None:
        columns.append(group_column)
        types[group_column] = str
    table = pd.read_csv(path, sep=delimiter, usecols=columns, dtype=types,
                        keep_default_na=False, na_values=spec.preprocessing["missing_tokens"],
                        skip_blank_lines=False, encoding="utf-8-sig")
    if spec.id_column is None:
        ids = pd.RangeIndex(1, len(table) + 1).astype(str)
    else:
        ids = table.pop(spec.id_column).str.strip()
        if ids.isna().any() or ids.eq("").any() or ids.duplicated().any():
            raise ValueError("Missing or duplicate sample ID")
    if source is not None:
        ids = [f"{source}:{identifier}" for identifier in ids]
    table.index = pd.Index(ids, name="sample_id")
    labels = table.pop(spec.target)
    if labels.isna().any() or set(labels) != set(spec.classes):
        raise ValueError("Dataset labels differ from declared classes")
    features = table.loc[:, list(spec.features)]
    if np.isinf(features.loc[:, list(numeric)].to_numpy()).any():
        raise ValueError("Unexpected infinite numeric value")
    groups = table[group_column] if group_column is not None else None
    time_column = spec.csv.get("time_column")
    times = features[time_column] if time_column is not None else None
    if groups is not None and (groups.isna().any() or groups.str.strip().eq("").any()):
        raise ValueError("Missing group ID")
    if times is not None and (not pd.api.types.is_numeric_dtype(times) or times.isna().any()):
        raise ValueError("Expected complete numeric time values")
    return Dataset(spec, features, labels, groups=groups, times=times)
