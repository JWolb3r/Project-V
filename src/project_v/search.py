"""Select a reference model or a shared configuration for local party models."""

import time
from dataclasses import asdict, replace
from statistics import mean

from .artifacts import digest, read_json, write_json
from .evaluation import evaluate
from .partitions import prepare_partition
from .trainers.vertical import fit_vertical
from .specs import (CentralEstimatorSpec, LocalEstimatorSpec,
                    SearchEstimatorSpec, party_trainer)


def _score_model(adapter, trainer, seed, features, labels, validation, truth, classes, scaler=None,
                 preprocessing=None):
    start = time.perf_counter()
    columns = features.columns.tolist()
    record = {"features": columns}
    try:
        if scaler is None and preprocessing is None:
            model = adapter.fit_model(trainer, seed, features, labels)
        elif scaler is None:
            model = adapter.fit_model(trainer, seed, features, labels, preprocessing)
        else:
            local_scaler = adapter.local_preparation(scaler, columns)
            model = adapter.fit_local_model(trainer, seed, features, labels, local_scaler)
            columns = local_scaler.feature_names_in_
        scores = adapter.predict_scores(model, validation.loc[:, columns], classes)
        metrics, _ = evaluate(scores, truth, classes)
        record.update(status="ok", macro_f1=metrics["macro_f1"])
    except ValueError as exc:
        record.update(status="failed", error=f"{type(exc).__name__}: {exc}")
    record["wall_seconds"] = time.perf_counter() - start
    return record


def score_local_candidate(adapter, trainer, seeds, block, labels, validation, truth, classes, scaler,
                          namespace, cache):
    if cache is None:
        return _score_model(adapter, trainer, seeds["model"], block, labels, validation, truth, classes, scaler)
    key = digest({
        "namespace": namespace, "trainer": asdict(trainer), "model_seed": seeds["model"],
        "fit_ids": block.index.tolist(), "validation_ids": validation.index.tolist(),
        "prepared_features": list(block.columns),
    })
    path = cache / f"{key}.json"
    started = time.perf_counter()
    try:
        saved = read_json(path)
        score = saved["score"]
        if (saved["key"] == key and saved["score_sha256"] == digest(score)
                and score["features"] == block.columns.tolist() and score["status"] == "ok"
                and type(score["macro_f1"]) in (int, float) and 0 <= score["macro_f1"] <= 1):
            return {**score, "wall_seconds": time.perf_counter() - started,
                    "reused": True, "score_cache_key": key}
    except (OSError, ValueError, KeyError, TypeError):
        pass
    result = _score_model(adapter, trainer, seeds["model"], block, labels, validation, truth, classes, scaler)
    if result["status"] == "ok":
        score = {name: result[name] for name in ("features", "status", "macro_f1")}
        write_json(path, {"key": key, "score": score, "score_sha256": digest(score)})
    return {**result, "wall_seconds": time.perf_counter() - started, "reused": False, "score_cache_key": key}


def score_fold(adapter, trainer, partition, seeds, X, y, fold, number, classes, preprocessing=None,
               stats_cache=None, score_namespace=None, score_cache=None):
    start = time.perf_counter()
    train, valid = fold["fit"], fold["validation"]
    features, labels = X.loc[train], y.loc[train]
    validation, truth = X.loc[valid], y.loc[valid]
    record = {"fold": number, "fit_ids_sha256": digest(train),
              "validation_ids_sha256": digest(valid)}
    if trainer.arm == "central":
        record.update(_score_model(adapter, trainer, seeds["model"], features, labels,
                                   validation, truth, classes, preprocessing=preprocessing))
    else:
        mapping, blocks, scaler = prepare_partition(adapter, features, partition, seeds["partition"],
                                                    preprocessing, labels, stats_cache)
        record["assignment_sha256"] = mapping.manifest()["assignment_sha256"]
        if trainer.arm in ("vertical_hpo", "secureboost_hpo"):
            try:
                if trainer.arm == "secureboost_hpo":
                    from .trainers.secureboost import fit_secureboost
                    model = fit_secureboost(trainer, blocks, labels, classes, mapping, scaler)
                else:
                    model = fit_vertical(trainer, blocks, labels, classes, mapping, scaler, seeds["model"])
                scores = model.predict_raw(validation)
                metrics, _ = evaluate(scores, truth, classes)
                record.update(status="ok", macro_f1=metrics["macro_f1"])
            except ValueError as exc:
                record.update(status="failed", error=f"{type(exc).__name__}: {exc}")
            record["wall_seconds"] = time.perf_counter() - start
            return record
        individual = getattr(trainer, "party", None) is not None
        parties = [trainer.party] if individual else range(partition.parties)
        results = []
        for party in parties:
            spec = party_trainer(trainer, party, partition.label_holder)
            score = score_local_candidate(adapter, spec, seeds, blocks[party], labels, validation, truth,
                                          classes, scaler, score_namespace, score_cache)
            results.append({"party": party, **score})
        if individual:
            record.update(results[0])
        else:
            record.update(parties=results, status="failed")
            if all(result["status"] == "ok" for result in results):
                record.update(status="ok", macro_f1=mean(result["macro_f1"] for result in results))
    record["wall_seconds"] = time.perf_counter() - start
    return record


def select_candidate(rows):
    valid = (row for row in rows if row["mean_macro_f1"] is not None)
    return max(valid, key=lambda row: row["mean_macro_f1"], default=None)


def search_reference(run, adapter, seeds, X_fit, y_fit, folds, directory, run_id, stats_cache=None,
                     score_cache=None):
    rows = []
    if stats_cache is None and run.partition.strategy not in ("identity", "RANDOM"):
        stats_cache = {}
    score_namespace = stats_cache.namespace if score_cache is not None else None
    spec = run.trainer
    configured = isinstance(spec, SearchEstimatorSpec)
    if configured:
        base = CentralEstimatorSpec(spec.family, spec.arm, spec.parameters)
        party = getattr(spec, "party", None)
        if party is not None:
            base = LocalEstimatorSpec(spec.family, spec.arm, spec.parameters, party)
        trainers = [replace(base, parameters=parameters) for parameters in spec.candidates]
    else:
        trainers = [replace(spec, C=strength) for strength in spec.C]
    for index, trainer in enumerate(trainers):
        results = [
            score_fold(adapter, trainer, run.partition, seeds, X_fit, y_fit, fold, number,
                       run.dataset.classes, getattr(run.dataset, "preprocessing", None), stats_cache,
                       score_namespace, score_cache)
            for number, fold in enumerate(folds)
        ]
        average = None
        if all(result["status"] == "ok" for result in results):
            average = mean(result["macro_f1"] for result in results)
        candidate = {"parameters": trainer.parameters} if configured else {"C": trainer.C}
        rows.append({"index": index, **candidate, "folds": results, "mean_macro_f1": average})

    rule = "highest_unrounded_mean_macro_f1_then_first_in_profile_order"
    if run.trainer.arm == "party_local":
        rule = "mean_party_macro_f1_per_fold_then_" + rule
    write_json(directory / "candidates.json", {"rule": rule, "candidates": rows})
    winner = select_candidate(rows)
    if winner is None:
        raise ValueError("No candidate completed all inner folds")
    winner_trainer = trainers[winner["index"]]
    parameters = (winner_trainer.parameters if configured else
                  {"C": winner_trainer.C, "max_iter": winner_trainer.max_iter})
    write_json(directory / "winner.json", {
        "run_id": run_id, "fit_ids_sha256": digest(X_fit.index.tolist()),
        "candidate_index": winner["index"], "mean_macro_f1": winner["mean_macro_f1"],
        "model_parameters": parameters, "rule": rule,
    })
    return winner_trainer
