"""Fit a vertical column assignment and create aligned party views."""

from dataclasses import dataclass
from time import perf_counter

import numpy as np

from .artifacts import digest
from .hardware import ResidentMemorySample
from .partition_strategies import (INFORMATION_TARGETS, STRATEGIES, calculate_statistics,
                                   diagnostics, optimize_owners, requested_shares, semantic_owners)
from .specs import RandomPartitionSpec
from .views import party_blocks


@dataclass(frozen=True)
class PartitionMap:
    spec: RandomPartitionSpec
    seed: int
    columns: tuple[str, ...]
    origins: tuple[str, ...]
    owners: tuple[int, ...]
    statistics: dict | None = None

    def party_columns(self, party):
        return [name for name, owner in zip(self.columns, self.owners) if owner == party]

    def manifest(self):
        assignment = dict(zip(self.columns, self.owners))
        result = {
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
        if self.statistics is not None:
            result.update(self.statistics)
        return result


def fit_partition(prepared_fit, origins, spec, seed, labels=None, stats_cache=None, *, diagnose=False):
    if not diagnose:
        return _fit_partition(prepared_fit, origins, spec, seed, labels, stats_cache, diagnose=False)
    with ResidentMemorySample() as memory:
        mapping = _fit_partition(prepared_fit, origins, spec, seed, labels, stats_cache, diagnose=True)
    mapping.statistics["metrics"].update(memory.metrics())
    return mapping


def _fit_partition(prepared_fit, origins, spec, seed, labels, stats_cache, *, diagnose):
    started = perf_counter()
    columns = tuple(prepared_fit.columns)
    if prepared_fit.empty or not prepared_fit.index.is_unique or not prepared_fit.columns.is_unique:
        raise ValueError("Partition fit needs nonempty data with unique rows and columns")
    if set(origins) != set(columns) or not all(isinstance(v, str) and v for v in origins.values()):
        raise ValueError("Every prepared column requires a raw feature origin")
    if spec.strategy not in STRATEGIES or spec.information_distribution not in INFORMATION_TARGETS:
        raise ValueError("Unsupported partition strategy or information distribution")
    if spec.unit not in ("encoded_column", "raw_feature_group"):
        raise ValueError("Unsupported partition unit")
    sources = tuple(origins[c] for c in columns)
    units = columns if spec.unit == "encoded_column" else sources
    distinct = list(dict.fromkeys(units))
    if not 1 <= spec.parties <= len(distinct):
        raise ValueError("Not enough assignment units for nonempty party blocks")
    positions = {name: i for i, name in enumerate(distinct)}
    indices = np.asarray([positions[unit] for unit in units])
    target = requested_shares(spec)
    strategy = spec.strategy
    uses_labels = (target is not None or strategy.startswith("INTERACTION")
                   or strategy == "HYBRID_OPTIMIZATION")
    if strategy == "RANDOM":
        order = np.random.default_rng(seed).permutation(len(distinct))
        owners = {distinct[i]: rank % spec.parties for rank, i in enumerate(order)}
        assignment = [owners[u] for u in units]
    elif strategy == "SEQUENTIAL":
        owners = np.empty(len(distinct), dtype=int)
        for party, block in enumerate(np.array_split(np.arange(len(distinct)), spec.parties)):
            owners[block] = party
        assignment = owners[indices]
    elif strategy == "SEMANTIC":
        assignment = semantic_owners(units, sources, spec)
    statistics = None
    if strategy != "RANDOM" or diagnose:
        measures = {"correlation", "information"}
        if labels is not None or uses_labels:
            measures.update(("interaction", "relevance"))
        cache_key = (seed, tuple(prepared_fit.index), columns, tuple(sorted(measures)))
        fitted = stats_cache.get(cache_key) if stats_cache is not None else None
        cache_hit = fitted is not None
        if fitted is None:
            fitted = calculate_statistics(prepared_fit, labels, seed, measures)
            if stats_cache is not None:
                stats_cache[cache_key] = fitted
        if strategy not in ("RANDOM", "SEQUENTIAL", "SEMANTIC"):
            assignment = optimize_owners(fitted, indices, spec, seed, target)[indices]
        metrics, achieved = diagnostics(fitted, assignment, spec.parties, target)
        metrics["partition_seconds"] = perf_counter() - started
        metrics["statistics_cache_hit"] = cache_hit
        statistics = {"uses_labels": uses_labels, "uses_cross_party_statistics":
                      strategy not in ("RANDOM", "SEQUENTIAL", "SEMANTIC"),
                      "diagnostics_use_fit_labels": labels is not None,
                      "requested_information_shares": None if target is None else target.tolist(),
                      "achieved_information_shares": None if achieved is None else achieved.tolist(),
                      "metrics": metrics}
    return PartitionMap(spec, seed, columns, sources, tuple(map(int, assignment)), statistics)


def prepare_partition(adapter, features, spec, seed, preprocessing=None, labels=None, stats_cache=None,
                      *, diagnose=False):
    if preprocessing is None:
        scaler, prepared, origins = adapter.fit_preparation(features)
    else:
        scaler, prepared, origins = adapter.fit_preparation(features, preprocessing)
    mapping = fit_partition(prepared, origins, spec, seed, labels, stats_cache, diagnose=diagnose)
    return mapping, party_blocks(prepared, mapping), scaler


def prepare_party_fit(adapter, features, spec, party, seed):
    mapping, blocks, scaler = prepare_partition(adapter, features, spec, seed)
    block = blocks[party]
    return mapping, block, adapter.local_preparation(scaler, block.columns)
