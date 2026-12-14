"""Repeated catalog ANOVA study: fixed vs greedy local partitions and global rank search.

Raw-column groups stay intact after encoding. All fitted preparation is fold-local.
Plaintext benchmark, no protected training. Optional row caps are exploratory.
"""
import argparse
import csv
import json
import tomllib
from pathlib import Path
from time import perf_counter

import numpy as np
import pandas as pd
from sklearn.base import clone
from sklearn.feature_selection import f_classif
from sklearn.metrics import f1_score
from threadpoolctl import threadpool_limits

from .catalog import dataset_names
from .config import parse_profile, parse_preprocessing
from .datasets import load_dataset
from .preprocessing import ColumnPreparation
from .preprocessing_benchmark import random_partition, swap_partition
from .splits import derive_seeds, make_split, validate_split
from .vertical_controlled_study import model_for, MODELS
from .vertical_preprocessing import allocate_budget

SEEDS = [42, 123, 456, 789, 101, 202, 303, 404, 505, 606]


def profile_for(profiles, name):
    with (profiles / "datasets" / (name + ".toml")).open("rb") as f:
        entry = tomllib.load(f)
    profile = parse_profile(dict(schema_version=1, dataset=entry["dataset"],
        split=entry.get("split", dict(strategy="stratified", selection_fraction=.2,
                                       test_fraction=.2, inner_folds=3)),
        trainer=dict(family="logistic", arm="central", C=1.0, max_iter=1000),
        repeats=[42]))
    return profile, entry["data_directory"]


def capped_ids(ids, y, limit, seed):
    if not limit or len(ids) <= limit:
        return list(ids)
    # Guarantee at least one observation of every class in the original split.
    rng = np.random.default_rng(seed)
    labels = y.loc[ids].to_numpy()
    classes, inverse, counts = np.unique(labels, return_inverse=True, return_counts=True)
    if limit < len(classes):
        raise ValueError("Row limit smaller than number of classes")
    quotas = allocate_budget(tuple(map(int, counts)), int(limit))
    chosen = []
    for i, count in enumerate(quotas):
        chosen.extend(rng.choice(np.flatnonzero(inverse == i), count, replace=False).tolist())
    return [ids[i] for i in sorted(chosen)]


def starts(width, parties, count):
    if width < parties:
        raise ValueError("Not enough raw features for requested parties")
    rng = np.random.default_rng(2026)
    out = []
    seen = set()
    for _ in range(count * 100):
        g = random_partition(width, parties, rng)
        if g not in seen:
            seen.add(g)
            out.append(g)
            if len(out) == count:
                return out
    raise ValueError("Not enough distinct balanced partitions")


def prepare(data, fit, ev, fit_cap, eval_cap, seed, fraction, parties):
    started = perf_counter()
    fit = capped_ids(fit, data.y, fit_cap, seed)
    ev = capped_ids(ev, data.y, eval_cap, seed + 1)
    if set(fit).intersection(ev):
        raise ValueError("Fit/evaluation overlap")
    raw = data.X.loc[fit]
    settings = getattr(data.spec, "preprocessing", None)
    if settings is None:
        settings = parse_preprocessing({}, data.spec.features)
    prep = ColumnPreparation(settings).fit(raw)
    a = prep.transform(raw)
    b = prep.transform(data.X.loc[ev])
    # Canonical order, and explicit raw-column ownership for one-hot outputs.
    names = list(a.columns)
    raw_indices = {name: i for i, name in enumerate(data.spec.features)}
    origins = np.array([raw_indices[prep.origins_[name]] for name in names])
    x, z = a.to_numpy(dtype=float), b.to_numpy(dtype=float)
    y, v = data.y.loc[fit].to_numpy(), data.y.loc[ev].to_numpy()
    if not np.isfinite(x).all() or not np.isfinite(z).all():
        raise ValueError("Nonfinite prepared features")
    k = max(parties, int(round(x.shape[1] * fraction)))
    if k > x.shape[1]:
        raise ValueError("Invalid feature budget")
    return dict(x=x, z=z, y=y, v=v, origins=origins, names=names, k=k,
                base_seconds=perf_counter()-started, n_fit=len(fit), n_eval=len(ev))


def rank_columns(x, y, columns):
    with np.errstate(divide="ignore", invalid="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.filterwarnings("ignore", message="Features .* are constant.")
            scores = f_classif(x[:, columns], y)[0]
    scores = np.where(np.isnan(scores), -np.inf, scores)
    return columns[np.argsort(scores, kind="mergesort")[::-1]]


def select(ctx, groups=None, ranks=None, fraction=None):
    x, y, k = ctx["x"], ctx["y"], ctx["k"]
    if groups is None:
        if ranks is None:
            return np.arange(x.shape[1])
        order = rank_columns(x, y, np.arange(x.shape[1]))
        # Candidate is a rule over normalized ANOVA ranks, valid even when
        # one-hot vocabularies and widths differ between training folds.
        n = len(order)
        keep = list(range(k))
        if ranks:
            for a, b in ranks:
                if n > k:
                    drop = min(k-1, int(a*k))
                    add = k + min(n-k-1, int(b*(n-k)))
                    if drop in keep and add not in keep:
                        keep[keep.index(drop)] = add
        return np.sort(order[keep])
    blocks = [np.flatnonzero(np.isin(ctx["origins"], group)) for group in groups]
    quotas = allocate_budget(tuple(map(len, blocks)), k)
    chosen = [rank_columns(x, y, block)[:q] for block, q in zip(blocks, quotas)]
    return np.sort(np.concatenate(chosen))


def evaluate(ctx, model, groups=None, ranks=None, details=False):
    started = perf_counter()
    cols = select(ctx, groups, ranks)
    a, b = ctx["x"][:, cols], ctx["z"][:, cols]
    reduction = perf_counter()-started
    started = perf_counter()
    fitted = clone(model).fit(a, ctx["y"])
    fit = perf_counter()-started
    started = perf_counter()
    pred = fitted.predict(b)
    score = f1_score(ctx["v"], pred, average="macro", zero_division=0)
    evaluation = perf_counter()-started
    result = dict(macro_f1=float(score), features=int(len(cols)),
                  original_features=int(ctx["x"].shape[1]), n_fit=ctx["n_fit"],
                  n_eval=ctx["n_eval"], base_seconds=ctx["base_seconds"],
                  reduction_seconds=reduction, model_fit_seconds=fit,
                  evaluation_seconds=evaluation,
                  final_seconds=ctx["base_seconds"]+reduction+fit+evaluation)
    if details:
        result["selected_features"] = [ctx["names"][i] for i in cols]
    return result


def search(folds, model, start, candidates, rng, propose, evaluate_candidate):
    started = perf_counter()
    best, best_score = start, -1.0
    trace, seen = [], set()
    candidate = start
    for _ in range(candidates * 100):
        if candidate not in seen:
            seen.add(candidate)
            scores = [evaluate_candidate(ctx, model, candidate)["macro_f1"] for ctx in folds]
            score = float(np.mean(scores))
            trace.append(dict(candidate=candidate, cv_macro_f1=score, fold_scores=scores))
            if score > best_score:
                best, best_score = candidate, score
            if len(trace) == candidates:
                break
        candidate = propose(best, rng)
    if len(trace) != candidates:
        raise RuntimeError("Search exhausted before reaching candidate budget")
    return best, best_score, len(trace)*len(folds), perf_counter()-started, trace


def global_proposal(best, rng):
    # Fixed rank-swap rule, learned separately on each fit fold.
    return best + ((float(rng.random()), float(rng.random())),)


def run_repeat(data, profile, seed, args, partitions, output):
    seeds = derive_seeds(seed)
    split = make_split(data, profile.split, seeds)
    validate_split(split, data, profile.split, seeds)
    p = split["parts"]
    final = prepare(data, p["fit"], p["test"], args.fit_cap, args.eval_cap,
                    seed, args.keep, args.parties)
    folds = [prepare(data, f["fit"], f["validation"], args.fit_cap, args.eval_cap,
                     seed + 1000 + i*2, args.keep, args.parties)
             for i, f in enumerate(p["folds"])]
    rows = []
    for name in args.models:
        model = model_for(name, seed)
        trace = []
        def add(mode, part_id, groups=None, ranks=None, cv=None, fits=0, seconds=0):
            r = evaluate(final, model, groups, ranks, details=True)
            rows.append(dict(dataset=data.spec.id, model=name, seed=seed, mode=mode,
                             partition=part_id, search_cv_f1=cv, search_fits=fits,
                             search_seconds=seconds, split_hash=split["ids_sha256"],
                             groups=groups, rank_swaps=ranks, **r))
        add("baseline", -1)
        add("central_anova", -1, ranks=())
        for i, g in enumerate(partitions):
            add("vertical_fixed", i, groups=g)
            rng = np.random.default_rng(np.random.SeedSequence([seed, i, 2026]))
            best, cv, fits, seconds, t = search(
                folds, model, g, args.candidates, rng, swap_partition,
                lambda ctx, est, candidate: evaluate(ctx, est, groups=candidate))
            add("vertical_optimized", i, groups=best, cv=cv, fits=fits, seconds=seconds)
            trace.append(dict(mode="vertical_optimized", partition=i, candidates=t))
            # Match the number of global searches and their CV fit budget.
            rng = np.random.default_rng(np.random.SeedSequence([seed, i, 2027]))
            best, cv, fits, seconds, t = search(
                folds, model, (), args.candidates, rng, global_proposal,
                lambda ctx, est, candidate: evaluate(ctx, est, ranks=candidate))
            add("global_optimized", i, ranks=best, cv=cv, fits=fits, seconds=seconds)
            trace.append(dict(mode="global_optimized", partition=i, candidates=t))
        print(f"  {data.spec.id} seed={seed} {name}: {2+3*len(partitions)} final fits", flush=True)
        (output / f"{data.spec.id}_{name}_{seed}_search.json").write_text(
            json.dumps(trace, indent=2, allow_nan=False), encoding="utf-8")
    return rows


def write_csv(path, rows):
    fields = [k for k in rows[0] if k not in ("groups", "rank_swaps", "selected_features")]
    tmp = path.with_suffix(".tmp")
    with tmp.open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    tmp.replace(path)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles", type=Path, default=Path("profiles"))
    parser.add_argument("--data-root", type=Path, default=Path("Data"))
    parser.add_argument("--datasets", nargs="+")
    parser.add_argument("--models", nargs="+", choices=MODELS, default=list(MODELS))
    parser.add_argument("--seeds", nargs="+", type=int, default=SEEDS)
    parser.add_argument("--parties", type=int, default=4)
    parser.add_argument("--partitions", type=int, default=10)
    parser.add_argument("--candidates", type=int, default=5)
    parser.add_argument("--keep", type=float, default=.5)
    parser.add_argument("--fit-cap", type=int, default=5000)
    parser.add_argument("--eval-cap", type=int, default=2000)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    names = args.datasets or dataset_names(args.profiles)
    if (args.parties < 2 or args.partitions < 1 or args.candidates < 1
            or not 0 < args.keep < 1 or min(args.fit_cap, args.eval_cap) < 0
            or len(set(args.seeds)) != len(args.seeds) or min(args.seeds) < 0
            or len(set(names)) != len(names) or len(set(args.models)) != len(args.models)):
        parser.error("Invalid study settings")
    args.output.mkdir(parents=True, exist_ok=True)
    if any(args.output.iterdir()):
        parser.error("Choose an empty output folder")
    manifest = vars(args).copy()
    manifest.update(datasets=names, method="anova", partition_unit="raw_feature_group",
                    execution="sequential", global_search="greedy_normalized_anova_rank_swaps",
                    shared_column_preparation=True)
    (args.output / "manifest.json").write_text(json.dumps(manifest, indent=2, default=str), encoding="utf-8")
    rows, failures = [], []
    with threadpool_limits(limits=1):
        for name in names:
            try:
                profile, directory = profile_for(args.profiles, name)
                data = load_dataset(profile.dataset, args.data_root / directory)
                partitions = starts(len(data.spec.features), args.parties, args.partitions)
                for seed in args.seeds:
                    new = run_repeat(data, profile, seed, args, partitions, args.output)
                    rows.extend(new)
                    write_csv(args.output / "summary.csv", rows)
                    (args.output / f"{name}_{seed}_final.json").write_text(
                        json.dumps(new, indent=2, allow_nan=False), encoding="utf-8")
            except Exception as exc:
                failures.append(dict(dataset=name, error=type(exc).__name__+": "+str(exc)))
                print(f"FAILED {name}: {exc}", flush=True)
            finally:
                (args.output / "failures.json").write_text(json.dumps(failures, indent=2), encoding="utf-8")
    print(f"Final rows: {len(rows)}; search fits: {sum(r['search_fits'] for r in rows)}; failed datasets: {len(failures)}", flush=True)
    if failures:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
