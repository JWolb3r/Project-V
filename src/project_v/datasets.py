import csv
import hashlib
import io
from dataclasses import dataclass

import numpy as np
import pandas as pd

from .specs import DatasetSpec


@dataclass
class Dataset:
    spec: DatasetSpec
    X: pd.DataFrame
    y: pd.Series


def load_dataset(spec, data_root):
    path = data_root / spec.filename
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
    features = frame.loc[:, list(spec.features)].apply(pd.to_numeric, errors="raise").astype(float)
    if not np.isfinite(features.to_numpy()).all():
        raise ValueError("Expected finite numeric features")
    return Dataset(spec, features, labels)
