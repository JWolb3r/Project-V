"""Bounded plaintext search for local ANOVA/PCA with a central Random Forest.

Numeric, finite data only in this pilot. All learned state is fold-local.
"""

import argparse
import json
from collections import OrderedDict
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.datasets import load_breast_cancer, make_classification
from sklearn.decomposition import PCA
from sklearn.ensemble import RandomForestClassifier
from sklearn.feature_selection import f_classif
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.preprocessing import StandardScaler
from threadpoolctl import threadpool_limits

from .vertical_preprocessing import allocate_budget


def canonical(groups):
    return tuple(sorted(tuple(sorted(map(int, group))) for group in groups))


def random_partition(width, parties, rng):
    return canonical(np.array_split(rng.permutation(width).tolist(), parties))


def swap_partition(groups, rng):
    a, b = rng.choice(len(groups), 2, replace=False)
    changed = [list(group) for group in groups]
    i, j = rng.integers(len(changed[a])), rng.integers(len(changed[b]))
    changed[a][i], changed[b][j] = changed[b][j], changed[a][i]
    return canonical(changed)


class FoldCache:
    """One fixed train/evaluation split; bounded LRU for projected array pairs."""

    def __init__(self, train, valid, labels, enabled, max_bytes):
        self.train, self.valid, self.labels = train, valid, labels
        self.enabled, self.max_bytes = enabled, max_bytes
        self.prepared = self.scores = None
        self.projections = OrderedDict()
        self.bytes = self.hits = self.misses = self.base_fits = self.anova_fits = self.pca_fits = 0

    def base(self):
        if self.prepared is not None:
            return self.prepared
        scaler = StandardScaler().fit(self.train)
        pair = scaler.transform(self.train), scaler.transform(self.valid)
        self.base_fits += 1
        if self.enabled:
            self.prepared = pair
        return pair

    def reduce(self, groups, k, components):
        train, valid = self.base()
        widths = tuple(map(len, groups))
        quotas = allocate_budget(widths, k) if k is not None else widths
        caps = tuple(min(len(train), q) for q in quotas)
        dims = allocate_budget(caps, components) if components is not None else (None,) * len(groups)
        scores = None
        if k is not None:
            if self.scores is None:
                scores = f_classif(train, self.labels)[0]
                self.anova_fits += 1
                if self.enabled:
                    self.scores = scores
            else:
                scores = self.scores
        outputs = []
        for group, quota, dim in zip(groups, quotas, dims):
            selected = tuple(group)
            if scores is not None:
                rank = np.where(np.isnan(scores[list(group)]), -np.inf, scores[list(group)])
                positions = np.sort(np.argsort(rank, kind="mergesort")[-quota:])
                selected = tuple(group[i] for i in positions)
            if dim is None:
                outputs.append((train[:, selected], valid[:, selected]))
                continue
            key = selected, dim
            if self.enabled and key in self.projections:
                self.hits += 1
                self.projections.move_to_end(key)
                outputs.append(self.projections[key])
                continue
            self.misses += 1
            self.pca_fits += 1
            pca = PCA(n_components=dim, svd_solver="full").fit(train[:, selected])
            pair = pca.transform(train[:, selected]), pca.transform(valid[:, selected])
            size = sum(x.nbytes for x in pair)
            if self.enabled and size <= self.max_bytes:
                while self.bytes + size > self.max_bytes:
                    _, old = self.projections.popitem(last=False)
                    self.bytes -= sum(x.nbytes for x in old)
                self.projections[key] = pair
                self.bytes += size
            outputs.append(pair)
        return tuple(np.concatenate(parts, axis=1) for parts in zip(*outputs))

    def stats(self):
        return {key: getattr(self, key) for key in ("hits", "misses", "base_fits", "anova_fits", "pca_fits", "bytes")}


def evaluate(fold, groups, k, components, y_valid, trees, seed):
    start = perf_counter()
    train, valid = fold.reduce(groups, k, components)
    prep = perf_counter() - start
    start = perf_counter()
    model = RandomForestClassifier(n_estimators=trees, random_state=seed, n_jobs=1).fit(train, fold.labels)
    fit = perf_counter() - start
    start = perf_counter()
    prediction = model.predict(valid)
    score = f1_score(y_valid, prediction, average="macro", zero_division=0)
    return {"macro_f1": float(score), "features": train.shape[1], "preprocessing_seconds": prep,
            "rf_fit_seconds": fit, "evaluation_seconds": perf_counter() - start}


def run_benchmark(X, y, *, parties=3, k=6, components=3, candidates=20, folds=3,
                  trees=30, seed=42, cache=True, cache_mb=64, strategy="random", max_seconds=None):
    """Select only on inner CV; refit winner and two baselines on outer train."""
    X, y = np.asarray(X, dtype=float), np.asarray(y)
    if X.ndim != 2 or y.ndim != 1 or len(X) != len(y) or not np.isfinite(X).all() or pd.isna(y).any():
        raise ValueError("Expected finite numeric X and aligned nonmissing labels")
    if any(type(v) is not int or v < 1 for v in (parties, candidates, folds, trees)) or not 2 <= parties <= X.shape[1] or folds < 2:
        raise ValueError("Invalid search dimensions")
    if strategy not in ("random", "greedy") or cache_mb < 0 or (max_seconds is not None and max_seconds <= 0):
        raise ValueError("Invalid search settings")
    for budget in (k, components):
        if budget is not None and (type(budget) is not int or not parties <= budget <= X.shape[1]):
            raise ValueError("Reduction budgets must be integer totals between parties and feature count")
    if k is not None and components is not None and components > k:
        raise ValueError("PCA budget exceeds selection budget")
    rng = np.random.default_rng(seed)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, stratify=y, random_state=seed)
    splits = list(StratifiedKFold(n_splits=folds, shuffle=True, random_state=seed).split(X_train, y_train))
    # Projection cache budget shared among inner folds; prepared matrices and scores excluded.
    contexts = [FoldCache(X_train[a], X_train[b], y_train[a], cache, int(cache_mb * 1024**2 / folds)) for a, b in splits]
    results, seen = [], set()
    best = None
    started = perf_counter()
    with threadpool_limits(limits=1):
        for _ in range(candidates * 50):
            if len(results) >= candidates or (results and max_seconds is not None and perf_counter() - started >= max_seconds):
                break
            groups = (swap_partition(best["groups"], rng) if strategy == "greedy" and best and rng.random() < 0.8
                      else random_partition(X.shape[1], parties, rng))
            if groups in seen:
                continue
            seen.add(groups)
            rows = [evaluate(ctx, groups, k, components, y_train[b], trees, seed) for ctx, (_, b) in zip(contexts, splits)]
            row = {"groups": groups, "cv_macro_f1": float(np.mean([r["macro_f1"] for r in rows])), "folds": rows}
            results.append(row)
            if best is None or row["cv_macro_f1"] > best["cv_macro_f1"]:
                best = row
        search_seconds = perf_counter() - started
        stats = {name: sum(ctx.stats()[name] for ctx in contexts) for name in contexts[0].stats()}
        global_group = (tuple(range(X.shape[1])),)
        final = {}
        for name, groups, sk, pc in (("baseline", global_group, None, None),
                                     ("central", global_group, k, components),
                                     ("vertical", best["groups"], k, components)):
            context = FoldCache(X_train, X_test, y_train, False, 0)
            final[name] = evaluate(context, groups, sk, pc, y_test, trees, seed)
    return {"seed": seed, "parties": parties, "k": k, "components": components, "trees": trees,
            "strategy": strategy, "cache": cache, "cache_mb": cache_mb, "max_seconds": max_seconds,
            "requested_candidates": candidates, "cv_folds": folds, "evaluated_candidates": len(results),
            "search_seconds": search_seconds, "cache_stats": stats, "winner": best, "test": final,
            "candidates": results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--dataset", choices=("synthetic", "wisconsin"), default="synthetic")
    for name, default in (("parties", 3), ("k", 6), ("components", 3), ("candidates", 20), ("folds", 3), ("trees", 30), ("seed", 42), ("cache-mb", 64)):
        parser.add_argument("--" + name, type=int, default=default)
    parser.add_argument("--strategy", choices=("random", "greedy"), default="random")
    parser.add_argument("--max-seconds", type=float)
    parser.add_argument("--no-cache", action="store_true")
    parser.add_argument("--output", type=Path)
    args = vars(parser.parse_args())
    dataset, output, cache = args.pop("dataset"), args.pop("output"), not args.pop("no_cache")
    X, y = (make_classification(n_samples=240, n_features=10, n_informative=5, n_redundant=3, random_state=42)
            if dataset == "synthetic" else load_breast_cancer(return_X_y=True))
    result = run_benchmark(X, y, cache=cache, **args)
    result["dataset"] = dataset
    rendered = json.dumps(result, indent=2)
    if output:
        output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)


if __name__ == "__main__":
    main()
