"""Controlled comparison of global and sequential local preprocessing.

Numeric sklearn datasets; plaintext central classifier, no model HPO.
"""
import argparse
import csv
import json
from pathlib import Path
from time import perf_counter
import warnings

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.datasets import load_breast_cancer, load_wine, load_digits
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score
from sklearn.model_selection import StratifiedKFold, train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.svm import SVC
from threadpoolctl import threadpool_limits

from .preprocessing_benchmark import random_partition
from .vertical_preprocessing import VerticalReduction, concatenate_for_benchmark

DATASETS = {
    "wisconsin": (load_breast_cancer, 15, 23),
    "wine": (load_wine, 6, 9),
    "digits": (load_digits, 32, 48),
}
MODELS = ("rf", "lr", "svm", "knn")
PARTIES = 3
FOLDS = 3


def model_for(name, seed):
    return {
        "rf": RandomForestClassifier(n_estimators=30, random_state=seed, n_jobs=1),
        "lr": LogisticRegression(max_iter=1000, random_state=seed),
        "svm": SVC(kernel="rbf", random_state=seed),
        "knn": KNeighborsClassifier(n_neighbors=5, n_jobs=1),
    }[name]


def partitions(width, count):
    # Same predeclared candidate set for all models, methods and outer seeds.
    rng = np.random.default_rng(2026)
    result = []
    seen = set()
    for _ in range(count * 50):
        g = random_partition(width, PARTIES, rng)
        if g not in seen:
            result.append(g)
            seen.add(g)
        if len(result) == count:
            return result
    raise RuntimeError("Could not generate requested distinct partitions")


def evaluate(xtr, xev, ytr, yev, groups, k, pc, estimator, details=False):
    started = perf_counter()
    train, valid = {}, {}
    for i, group in enumerate(groups):
        # Each party fits its own scaler on its training rows only.
        a = np.asfortranarray(xtr[:, group])
        b = np.asfortranarray(xev[:, group])
        names = [f"f{j:04d}" for j in group]
        scaler = StandardScaler().fit(a)
        train[i] = pd.DataFrame(scaler.transform(a), columns=names)
        valid[i] = pd.DataFrame(scaler.transform(b), columns=names)
    reducer = VerticalReduction(feature_selection_k=k, pca_components=pc,
                                execution="sequential", workers=1,
                                label_access="shared_fit_labels")
    with warnings.catch_warnings():
        # sklearn f_classif warns about constant columns; existing reducer ranks NaN last.
        warnings.filterwarnings("ignore", message="Features .* are constant.", category=UserWarning)
        warnings.filterwarnings("ignore", message="invalid value encountered in divide", category=RuntimeWarning)
        warnings.filterwarnings("ignore", message="divide by zero encountered in divide", category=RuntimeWarning)
        reducer.fit(train, pd.Series(ytr))
    a = concatenate_for_benchmark(reducer.transform(train))
    b = concatenate_for_benchmark(reducer.transform(valid))
    if pc is None:
        # Raw-feature arms must not differ merely by column order.
        names = sorted(a.columns)
        a, b = a.loc[:, names], b.loc[:, names]
    a, b = a.to_numpy(), b.to_numpy()
    prep = perf_counter() - started
    started = perf_counter()
    model = clone(estimator).fit(a, ytr)
    fit = perf_counter() - started
    started = perf_counter()
    pred = model.predict(b)
    score = f1_score(yev, pred, average="macro", zero_division=0)
    ev = perf_counter() - started
    result = {"macro_f1": float(score), "features": int(a.shape[1]),
              "preprocessing_seconds": prep, "model_fit_seconds": fit,
              "evaluation_seconds": ev, "final_seconds": prep + fit + ev}
    if details:
        result["groups"] = groups
        result["selected_features"] = reducer.selected_columns_
        result["pca"] = {i: {"input_features": reducer.selected_columns_[i],
                              "components": p.components_.tolist(),
                              "explained_variance_ratio": p.explained_variance_ratio_.tolist()}
                         for i, p in reducer.pcas_.items() if p is not None}
    return result, pred


def run_one(dataset, model_name, seed, candidates):
    loader, width, intermediate = DATASETS[dataset]
    X, y = loader(return_X_y=True)
    X = np.asarray(X, dtype=float)
    xtr, xte, ytr, yte = train_test_split(X, y, test_size=0.25,
                                         stratify=y, random_state=seed)
    splits = list(StratifiedKFold(n_splits=FOLDS, shuffle=True,
                                 random_state=seed).split(xtr, ytr))
    estimator = model_for(model_name, seed)
    global_group = (tuple(range(X.shape[1])),)
    choices = partitions(X.shape[1], candidates)
    fixed = choices[0]
    rows = []
    traces = {}
    predictions = {}

    def final(method, mode, groups, k, pc, search_seconds=0.0, cv=None, fits=0):
        metrics, pred = evaluate(xtr, xte, ytr, yte, groups, k, pc, estimator, True)
        row = dict(dataset=dataset, model=model_name, seed=seed, method=method,
                   mode=mode, original_features=X.shape[1], parties=len(groups),
                   anova_k=k, pca_components=pc, search_seconds=search_seconds,
                   search_model_fits=fits, cv_macro_f1=cv, **metrics)
        rows.append(row)
        predictions[(method, mode)] = pred

    with threadpool_limits(limits=1):
        final("none", "central", global_group, None, None)
        final("none", "vertical_fixed", fixed, None, None)
        if not np.array_equal(predictions[("none", "central")],
                              predictions[("none", "vertical_fixed")]):
            raise RuntimeError("Baseline prediction parity failed; investigate before continuing")
        for method, k, pc in (("anova", width, None), ("pca", None, width),
                               ("anova_pca", intermediate, width)):
            final(method, "central", global_group, k, pc)
            final(method, "vertical_fixed", fixed, k, pc)
            started = perf_counter()
            trace = []
            for groups in choices:
                scores = [evaluate(xtr[a], xtr[b], ytr[a], ytr[b], groups,
                                   k, pc, estimator)[0]["macro_f1"] for a, b in splits]
                trace.append({"groups": groups, "fold_scores": scores,
                              "cv_macro_f1": float(np.mean(scores))})
            elapsed = perf_counter() - started
            winner = max(trace, key=lambda x: x["cv_macro_f1"])
            traces[method] = trace
            final(method, "vertical_optimized", winner["groups"], k, pc,
                  elapsed, winner["cv_macro_f1"], len(trace) * FOLDS)
    assert len(rows) == 11
    return {"dataset": dataset, "model": model_name, "seed": seed,
            "fixed_partition": fixed, "baseline_prediction_parity": True,
            "results": rows, "search": traces}


def write_summary(path, rows):
    fields = [k for k in rows[0] if k not in ("groups", "selected_features", "pca")]
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)
    tmp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--candidates", type=int, default=20)
    parser.add_argument("--datasets", nargs="+", choices=DATASETS, default=list(DATASETS))
    parser.add_argument("--models", nargs="+", choices=MODELS, default=list(MODELS))
    parser.add_argument("--seeds", nargs="+", type=int, default=[42, 123, 456])
    args = parser.parse_args()
    if args.candidates < 1:
        parser.error("--candidates must be positive")
    args.output.mkdir(parents=True, exist_ok=True)
    if any(args.output.iterdir()):
        parser.error("Output directory must be empty; choose a fresh run directory")
    manifest = {"datasets": args.datasets, "models": args.models, "seeds": args.seeds,
                "candidates": args.candidates, "parties": PARTIES, "folds": FOLDS,
                "partition_seed": 2026, "execution": "sequential",
                "cache": False, "test_fraction": 0.25, "model_hpo": False}
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    rows = []
    total = len(args.datasets) * len(args.models) * len(args.seeds)
    counter = 0
    start = perf_counter()
    for dataset in args.datasets:
        for seed in args.seeds:
            for model in args.models:
                counter += 1
                print(f"[{counter}/{total}] {dataset} | {model} | seed={seed}", flush=True)
                result = run_one(dataset, model, seed, args.candidates)
                (args.output / f"{dataset}_{model}_{seed}.json").write_text(
                    json.dumps(result, indent=2, allow_nan=False), encoding="utf-8")
                rows.extend(result["results"])
                write_summary(args.output / "summary.csv", rows)
                for row in result["results"]:
                    print(f"  {row['method']:10} {row['mode']:19} F1={row['macro_f1']:.6f} "
                          f"d={row['features']} search={row['search_seconds']:.2f}s", flush=True)
                print(f"  elapsed={perf_counter()-start:.1f}s", flush=True)
    print(f"COMPLETE: {len(rows)} final results, "
          f"{sum(r['search_model_fits'] for r in rows)} search fits, "
          f"{perf_counter()-start:.1f}s", flush=True)
    print(args.output.resolve(), flush=True)


if __name__ == "__main__":
    main()
