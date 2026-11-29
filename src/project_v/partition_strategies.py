"""Reproducible partition objectives fitted to aligned training observations."""

from math import log

import numpy as np
import pandas as pd


STRATEGIES = (
    "RANDOM", "SEQUENTIAL", "SEMANTIC", "CORRELATION_GROUPING", "CORRELATION_DISPERSION",
    "FEATURE_IMPORTANCE_BALANCING", "FEATURE_IMPORTANCE_CONCENTRATION",
    "MUTUAL_INFORMATION_GROUPING", "MUTUAL_INFORMATION_DISPERSION",
    "INTERACTION_GROUPING", "INTERACTION_DISPERSION", "HYBRID_OPTIMIZATION",
)
INFORMATION_TARGETS = {
    "UNCONTROLLED": None, "BALANCED": (0.3333, 0.3333, 0.3334),
    "SLIGHTLY_CONCENTRATED": (0.5, 0.3, 0.2), "CONCENTRATED": (0.7, 0.2, 0.1),
    "HIGHLY_CONCENTRATED": (0.9, 0.07, 0.03),
}
HYBRID_WEIGHTS = dict.fromkeys(("correlation", "information", "feature_balance", "interaction"), 0.25)
STAT_SAMPLE_SIZE = 4096
MI_BINS = 8


def requested_shares(spec):
    if getattr(spec, "target_weights", ()):
        return np.asarray(spec.target_weights)
    target = INFORMATION_TARGETS[spec.information_distribution]
    if spec.strategy == "FEATURE_IMPORTANCE_BALANCING" and target is None:
        target = INFORMATION_TARGETS["BALANCED"]
    if spec.strategy == "FEATURE_IMPORTANCE_CONCENTRATION" and target is None:
        target = INFORMATION_TARGETS["HIGHLY_CONCENTRATED"]
    if target is None:
        return None
    if spec.parties == 1:
        return np.ones(1)
    if spec.parties == 3:
        return np.asarray(target)
    if target == INFORMATION_TARGETS["BALANCED"]:
        return np.full(spec.parties, 1 / spec.parties)
    return np.asarray([target[0]] + [(1 - target[0]) / (spec.parties - 1)] * (spec.parties - 1))


def discretize(values):
    distinct, codes = np.unique(values, return_inverse=True)
    if len(distinct) <= MI_BINS:
        return codes
    bounds = np.unique(np.quantile(values, np.arange(1, MI_BINS) / MI_BINS))
    return np.searchsorted(bounds, values, side="left")


def mutual_information(left, right):
    rows, cols = int(left.max()) + 1, int(right.max()) + 1
    counts = np.bincount(left * cols + right, minlength=rows * cols).reshape(rows, cols)
    i, j = counts.nonzero()
    observed = counts[i, j].astype(float)
    return float((observed * np.log(observed * len(left) /
                                    (counts.sum(axis=1)[i] * counts.sum(axis=0)[j]))).sum() / len(left))


def calculate_statistics(frame, labels, seed, measures):
    sample = np.arange(len(frame))
    if len(sample) > STAT_SAMPLE_SIZE:
        sample = np.sort(np.random.default_rng(seed).choice(sample, STAT_SAMPLE_SIZE, replace=False))
    values = frame.iloc[sample].to_numpy(dtype=float)
    n = values.shape[1]
    correlation = information = interaction = relevance = None
    if "correlation" in measures:
        center = values - values.mean(axis=0)
        norms = np.linalg.norm(center, axis=0)
        standardized = np.divide(center, norms, out=np.zeros_like(center), where=norms > 0)
        correlation = np.abs(standardized.T @ standardized).clip(0, 1)
        np.fill_diagonal(correlation, 0)
    if {"information", "interaction", "relevance"}.intersection(measures):
        codes = [discretize(column) for column in values.T]
        if "relevance" in measures:
            if labels is None or not frame.index.equals(labels.index):
                raise ValueError("Relevance and interaction require aligned training labels")
            target, _ = pd.factorize(labels.iloc[sample])
            if (target < 0).any():
                raise ValueError("Missing training label")
            relevance = np.asarray([max(0, mutual_information(code, target)) for code in codes])
        if "information" in measures:
            information = np.zeros((n, n))
        if "interaction" in measures:
            interaction = np.zeros((n, n))
        if information is not None or interaction is not None:
            for i in range(n):
                for j in range(i + 1, n):
                    if information is not None:
                        value = max(0, mutual_information(codes[i], codes[j]))
                        information[i, j] = information[j, i] = value
                    if interaction is not None:
                        joint = codes[i] * (int(codes[j].max()) + 1) + codes[j]
                        value = max(0, mutual_information(joint, target) - relevance[i] - relevance[j])
                        interaction[i, j] = interaction[j, i] = value
    return {"correlation": correlation, "information": information, "interaction": interaction,
            "relevance": relevance, "sample_rows": len(sample)}


def shares(weights, owners, parties):
    total = weights.sum()
    return np.bincount(owners, weights=weights, minlength=parties) / total if total > 0 else None


def entropy(distribution):
    if distribution is None:
        return None
    positive = distribution[distribution > 0]
    return float(-(positive * np.log(positive)).sum() / log(len(distribution))) if len(distribution) > 1 else 1.0


def diagnostics(statistics, owners, parties, target):
    owners = np.asarray(owners)
    relevance = statistics["relevance"]
    achieved = shares(relevance, owners, parties) if relevance is not None else None
    within = owners[:, None] == owners
    upper = np.triu(np.ones(within.shape, dtype=bool), 1)
    inside, outside = upper & within, upper & ~within
    correlation = statistics["correlation"]
    result = {
        "feature_balance": entropy(shares(np.ones(len(owners)), owners, parties)),
        "information_balance": entropy(achieved),
        "information_target_deviation": float(np.abs(achieved - target).sum()) if achieved is not None and target is not None else None,
        "intra_party_correlation": float(correlation[inside].mean()) if correlation is not None and inside.any() else None,
        "inter_party_correlation": float(correlation[outside].mean()) if correlation is not None and outside.any() else None,
        "statistical_sample_rows": statistics["sample_rows"],
    }
    for source, key in (("correlation", "cross_party_dependency_ratio"),
                        ("information", "cross_party_mutual_information_ratio"),
                        ("interaction", "cross_party_interaction_ratio")):
        matrix = statistics[source]
        total = matrix[upper].sum() if matrix is not None else 0
        result[key] = float(matrix[outside].sum() / total) if total > 0 else None
    return result, achieved


def semantic_owners(units, origins, spec):
    groups = {}
    for index, origin in enumerate(origins):
        if origin not in spec.semantic_groups:
            raise ValueError(f"Missing semantic group for {origin}")
        groups.setdefault(spec.semantic_groups[origin], []).append(index)
    if len(groups) < spec.parties:
        raise ValueError("Too few semantic groups for nonempty parties")
    owners = np.empty(len(units), dtype=int)
    counts = np.zeros(spec.parties, dtype=int)
    for members in sorted(groups.values(), key=lambda indices: -len(indices)):
        party = counts.argmin()
        owners[members] = party
        counts[party] += len(members)
    return owners


def optimize_owners(statistics, unit_indices, spec, seed, target):
    count, parties = int(unit_indices.max()) + 1, spec.parties
    rng = np.random.default_rng(seed)
    memberships = np.eye(count)[unit_indices]
    counts = memberships.sum(axis=0)
    relevance = statistics["relevance"]
    relevance = memberships.T @ relevance if relevance is not None else np.zeros(count)
    pair_weights = np.zeros((count, count))
    hybrid = spec.hybrid_weights or HYBRID_WEIGHTS
    for key, prefix in (("correlation", "CORRELATION"), ("information", "MUTUAL_INFORMATION"),
                        ("interaction", "INTERACTION")):
        matrix = statistics[key]
        if matrix is None:
            continue
        aggregated = memberships.T @ matrix @ memberships
        np.fill_diagonal(aggregated, 0)
        total = aggregated.sum()
        if total <= 0:
            continue
        if spec.strategy == "HYBRID_OPTIMIZATION" and (key != "information" or target is None):
            pair_weights += hybrid[key] * aggregated / total
        elif spec.strategy.startswith(prefix):
            sign = -1 if spec.strategy.endswith("DISPERSION") else 1
            pair_weights += sign * aggregated / total

    def balance_cost(owners):
        cost = 0.0
        achieved = shares(relevance, owners, parties)
        if target is not None and achieved is not None:
            weight = hybrid["information"] if spec.strategy == "HYBRID_OPTIMIZATION" else 1.0
            cost += weight * np.abs(achieved - target).sum()
        if spec.strategy == "HYBRID_OPTIMIZATION":
            cost += hybrid["feature_balance"] * np.abs(shares(counts, owners, parties) - 1 / parties).sum()
        return cost

    owners = rng.permutation(np.arange(count) % parties)
    current = balance_cost(owners)
    # Swap different parties while preserving capacity in the selected assignment units.
    for left, right in rng.integers(count, size=(max(250, min(8000, count * 25)), 2)):
        a, b = owners[left], owners[right]
        if a == b:
            continue
        delta = 2 * (pair_weights[left, owners == a].sum() - pair_weights[left, owners == b].sum()
                     + pair_weights[right, owners == b].sum() - pair_weights[right, owners == a].sum()
                     + 2 * pair_weights[left, right])
        owners[left], owners[right] = b, a
        next_cost = balance_cost(owners)
        if delta + next_cost - current < -1e-12:
            current = next_cost
        else:
            owners[left], owners[right] = a, b
    return owners
