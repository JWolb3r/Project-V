"""Local dimensionality reduction for disjoint, aligned vertical feature blocks.

This is a plaintext experiment API, not a protected federated protocol.
The inputs have already been imputed, encoded and scaled using fit-only state.
"""

from collections.abc import Mapping
from numbers import Integral
from time import perf_counter

import numpy as np
import pandas as pd
from joblib import Parallel, delayed
from sklearn.base import BaseEstimator
from sklearn.decomposition import PCA
from sklearn.feature_selection import f_classif
from sklearn.utils.validation import check_is_fitted
from threadpoolctl import threadpool_limits


def allocate_budget(capacities, total):
    """Allocate a fixed global count proportionally, at least one per block.

    Largest remaining proportional deficit wins; ties follow input block order.
    Capacities limit each party's allocation. No implicit budget clipping.
    """
    capacities = tuple(capacities)
    if not capacities or any(type(c) is not int or c < 1 for c in capacities):
        raise ValueError("Capacities must be positive integers")
    if type(total) is not int or not len(capacities) <= total <= sum(capacities):
        raise ValueError("Total budget must be between party count and total capacity")
    allocated = [1] * len(capacities)
    for _ in range(total - len(capacities)):
        i = max((i for i, cap in enumerate(capacities) if allocated[i] < cap),
                key=lambda i: (total * capacities[i] - allocated[i] * sum(capacities), -i))
        allocated[i] += 1
    return tuple(allocated)


def _blocks(blocks):
    if not isinstance(blocks, Mapping) or not blocks:
        raise ValueError("Expected a nonempty mapping of party IDs to DataFrames")
    index = None
    seen = set()
    for party, frame in blocks.items():
        if not isinstance(party, (str, Integral)) or isinstance(party, bool):
            raise ValueError("Party IDs must be strings or integers")
        if not isinstance(frame, pd.DataFrame) or frame.empty:
            raise ValueError("Each party needs a nonempty DataFrame")
        if not frame.index.is_unique or not frame.columns.is_unique:
            raise ValueError("Party row IDs and feature names must be unique")
        if not all(isinstance(c, str) for c in frame.columns):
            raise ValueError("Feature names must be strings")
        if index is None:
            index = frame.index
        elif not index.equals(frame.index):
            raise ValueError("Party row IDs must be aligned in identical order")
        if seen.intersection(frame.columns):
            raise ValueError("Each feature must belong to exactly one party")
        seen.update(frame.columns)
        if not np.isfinite(frame.to_numpy(dtype=float)).all():
            raise ValueError("Local reduction requires finite prepared features")
    return index


def _fit_party(frame, labels, k, components):
    started = perf_counter()
    with threadpool_limits(limits=1):
        scores = None
        if k is None:
            names = tuple(frame.columns)
        else:
            scores, _ = f_classif(frame.to_numpy(dtype=float), labels)
            # Match SelectKBest's stable ascending sort and preference for later
            # columns on ties; restore original order after selection.
            ranking = np.where(np.isnan(scores), -np.inf, scores)
            indices = np.sort(np.argsort(ranking, kind="mergesort")[-k:])
            names = tuple(frame.columns[i] for i in indices)
        selected = frame.loc[:, list(names)]
        pca = None
        if components is not None:
            if len(frame) < 2:
                raise ValueError("PCA requires at least two fit observations")
            pca = PCA(n_components=components, svd_solver="full").fit(selected)
    return names, scores, pca, perf_counter() - started


class VerticalReduction(BaseEstimator):
    """Local top-k followed by local PCA, with a fixed total output budget.

    Fit takes separate prepared blocks and optionally shared fit labels.
    Transform never requires labels, preserves rows and returns separate blocks.
    Concatenation is an explicit action for a trusted central ML benchmark.
    """

    def __init__(self, feature_selection_k=None, pca_components=None,
                 execution="sequential", workers=2, label_access="holder_only"):
        self.feature_selection_k = feature_selection_k
        self.pca_components = pca_components
        self.execution = execution
        self.workers = workers
        self.label_access = label_access

    def fit(self, blocks, y=None):
        index = _blocks(blocks)
        if self.execution not in ("sequential", "parallel"):
            raise ValueError("execution must be sequential or parallel")
        if type(self.workers) is not int or self.workers < 1:
            raise ValueError("workers must be a positive integer")
        if self.label_access not in ("holder_only", "shared_fit_labels"):
            raise ValueError("Unsupported label_access")
        if self.feature_selection_k is not None:
            if self.label_access != "shared_fit_labels":
                raise ValueError("Local ANOVA requires explicit shared_fit_labels in plaintext mode")
            if not isinstance(y, pd.Series) or not index.equals(y.index) or y.isna().any() or y.nunique() < 2:
                raise ValueError("ANOVA requires aligned, nonmissing fit labels with at least two classes")
            labels = y.to_numpy()
        else:
            labels = None
        parties = tuple(blocks)
        widths = tuple(int(blocks[p].shape[1]) for p in parties)
        ks = (allocate_budget(widths, self.feature_selection_k)
              if self.feature_selection_k is not None else (None,) * len(parties))
        selected_widths = tuple(w if k is None else k for w, k in zip(widths, ks))
        capacities = tuple(min(len(index), w) for w in selected_widths)
        if self.pca_components is None:
            components = (None,) * len(parties)
        elif type(self.pca_components) is int:
            components = allocate_budget(capacities, self.pca_components)
        elif type(self.pca_components) is float and 0 < self.pca_components < 1:
            components = (self.pca_components,) * len(parties)
        else:
            raise ValueError("pca_components must be a total integer budget or local variance fraction in (0, 1)")
        started = perf_counter()
        tasks = [(blocks[p], labels, k, c) for p, k, c in zip(parties, ks, components)]
        if self.execution == "parallel":
            fitted = Parallel(n_jobs=min(self.workers, len(parties)), backend="loky")(
                delayed(_fit_party)(*task) for task in tasks)
        else:
            fitted = [_fit_party(*task) for task in tasks]
        self.parties_ = parties
        self.input_columns_ = {p: tuple(blocks[p].columns) for p in parties}
        self.selected_columns_ = {p: result[0] for p, result in zip(parties, fitted)}
        self.scores_ = {p: result[1] for p, result in zip(parties, fitted)}
        self.pcas_ = {p: result[2] for p, result in zip(parties, fitted)}
        # Namespaced PCA names cannot collide with raw feature names: if any PCA
        # is active, all blocks have PCA and each party ordinal is unique.
        self.output_columns_ = {p: tuple(f"party_{i}__PC{j + 1}" for j in range(self.pcas_[p].n_components_))
                                if self.pcas_[p] is not None else self.selected_columns_[p]
                                for i, p in enumerate(parties)}
        self.fit_seconds_by_party_ = {p: result[3] for p, result in zip(parties, fitted)}
        self.fit_seconds_ = perf_counter() - started
        return self

    def transform(self, blocks):
        check_is_fitted(self, "parties_")
        _blocks(blocks)
        if set(blocks) != set(self.parties_):
            raise ValueError("Party set differs from fit")
        result = {}
        with threadpool_limits(limits=1):
            for party in self.parties_:
                frame = blocks[party]
                if tuple(frame.columns) != self.input_columns_[party]:
                    raise ValueError("Party feature schema differs from fit")
                selected = frame.loc[:, list(self.selected_columns_[party])]
                pca = self.pcas_[party]
                result[party] = (selected.copy() if pca is None else pd.DataFrame(
                    pca.transform(selected), index=frame.index, columns=self.output_columns_[party]))
        return result

    def fit_transform(self, blocks, y=None):
        return self.fit(blocks, y).transform(blocks)


def concatenate_for_benchmark(blocks):
    """Explicit plaintext central join for the downstream reference estimator."""
    _blocks(blocks)
    return pd.concat(list(blocks.values()), axis=1)
