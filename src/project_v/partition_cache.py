"""Persist reusable fit statistics as numeric arrays in an experiment output root."""

import os
from pathlib import Path
from tempfile import NamedTemporaryFile
from zipfile import BadZipFile

import numpy as np

from .artifacts import digest


MEASURES = ("correlation", "information", "interaction", "relevance")


class PartitionStatisticsCache:
    def __init__(self, root, dataset, environment):
        self.root = root / "partition-statistics"
        self.namespace = digest({"dataset": dataset, "environment": environment})
        self.memory = {}

    def path(self, key):
        return self.root / f"{digest([self.namespace, key])}.npz"

    def get(self, key):
        if key in self.memory:
            return self.memory[key]
        try:
            with np.load(self.path(key), allow_pickle=False) as arrays:
                sample_rows = arrays["sample_rows"]
                if sample_rows.ndim != 0 or sample_rows.dtype.kind not in "iu":
                    return None
                result = {"sample_rows": int(sample_rows)}
                columns = len(key[2])
                for name in MEASURES:
                    if name not in key[3]:
                        result[name] = None
                        continue
                    value = arrays[name]
                    shape = (columns,) if name == "relevance" else (columns, columns)
                    if value.shape != shape or value.dtype.kind != "f" or not np.isfinite(value).all():
                        return None
                    result[name] = value
        except (OSError, ValueError, KeyError, EOFError, BadZipFile):
            return None
        self.memory[key] = result
        return result

    def __setitem__(self, key, statistics):
        path = self.path(key)
        path.parent.mkdir(parents=True, exist_ok=True)
        with NamedTemporaryFile(dir=path.parent, delete=False) as stream:
            temporary = Path(stream.name)
        try:
            with temporary.open("wb") as stream:
                np.savez_compressed(stream, **{name: value for name, value in statistics.items()
                                                if value is not None})
            os.replace(temporary, path)
        finally:
            temporary.unlink(missing_ok=True)
        self.memory[key] = statistics
