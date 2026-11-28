"""Fit-only RANDOM assignment for the synthetic development adapter."""

from dataclasses import dataclass

import numpy as np

from .artifacts import digest
from .specs import RandomPartitionSpec
from .views import party_blocks


@dataclass(frozen=True)
class PartitionMap:
    spec: RandomPartitionSpec
    seed: int
    columns: tuple[str, ...]
    origins: tuple[str, ...]
    owners: tuple[int, ...]

    def party_columns(self, party):
        return [name for name, owner in zip(self.columns, self.owners) if owner == party]

    def manifest(self):
        assignment = dict(zip(self.columns, self.owners))
        return {
            "version": 1, "strategy": self.spec.strategy, "strategy_version": 1,
            "seed": self.seed, "unit": self.spec.unit, "label_holder": self.spec.label_holder,
            "parties": self.spec.parties, "uses_labels": False,
            "uses_cross_party_statistics": False,
            "information_distribution": self.spec.information_distribution,
            "achieved_information_shares": None,
            "columns": self.columns, "origins": dict(zip(self.columns, self.origins)),
            "owners": assignment, "assignment_sha256": digest(assignment),
            "column_counts": [self.owners.count(p) for p in range(self.spec.parties)],
        }


def fit_partition(prepared_fit, origins, spec, seed):
    columns = tuple(prepared_fit.columns)
    if prepared_fit.empty or not prepared_fit.index.is_unique or not prepared_fit.columns.is_unique:
        raise ValueError("Partition fit needs nonempty data with unique rows and columns")
    if set(origins) != set(columns) or not all(isinstance(v, str) and v for v in origins.values()):
        raise ValueError("Every prepared column requires a raw feature origin")
    if (spec.strategy, spec.information_distribution) != ("RANDOM", "UNCONTROLLED"):
        raise ValueError("Unsupported partition strategy or information distribution")
    if spec.unit not in ("encoded_column", "raw_feature_group"):
        raise ValueError("Unsupported partition unit")
    sources = tuple(origins[c] for c in columns)
    units = columns if spec.unit == "encoded_column" else sources
    distinct = list(dict.fromkeys(units))
    if not 1 <= spec.parties <= len(distinct):
        raise ValueError("Not enough assignment units for nonempty party blocks")
    order = np.random.default_rng(seed).permutation(len(distinct))
    owners = {distinct[i]: rank % spec.parties for rank, i in enumerate(order)}
    return PartitionMap(spec, seed, columns, sources, tuple(owners[u] for u in units))


def prepare_partition(adapter, features, spec, seed):
    scaler, prepared, origins = adapter.fit_preparation(features)
    mapping = fit_partition(prepared, origins, spec, seed)
    return mapping, party_blocks(prepared, mapping), scaler


def prepare_party_fit(adapter, features, spec, party, seed):
    mapping, blocks, scaler = prepare_partition(adapter, features, spec, seed)
    block = blocks[party]
    return mapping, block, adapter.local_preparation(scaler, block.columns)
