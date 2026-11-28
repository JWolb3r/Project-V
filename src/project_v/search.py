"""Fold-wise selection for the central and label-holder logistic references."""

import time
from dataclasses import replace
from statistics import mean

from .artifacts import digest, write_json
from .evaluation import evaluate
from .partitions import prepare_party_fit
from .specs import LocalTrainerSpec


def score_fold(adapter, trainer, partition, seeds, X, y, fold, number, classes):
    start = time.perf_counter()
    train, validation = fold["fit"], fold["validation"]
    features, labels = X.loc[train], y.loc[train]
    record = {"fold": number, "fit_ids_sha256": digest(train),
              "validation_ids_sha256": digest(validation)}
    if isinstance(trainer, LocalTrainerSpec):
        mapping, features, scaler = prepare_party_fit(
            adapter, features, partition, trainer.party, seeds["partition"],
        )
        record["assignment_sha256"] = mapping.manifest()["assignment_sha256"]
        fit = adapter.fit_local_model
        extra_args = (scaler,)
    else:
        fit = adapter.fit_model
        extra_args = ()
    columns = features.columns.tolist()
    record["features"] = columns
    try:
        model = fit(trainer, seeds["model"], features, labels, *extra_args)
    except ValueError as exc:
        record.update(status="failed", error=f"{type(exc).__name__}: {exc}")
    else:
        scores = adapter.predict_scores(model, X.loc[validation, columns], classes)
        metrics, _ = evaluate(scores, y.loc[validation], classes)
        record.update(status="ok", macro_f1=metrics["macro_f1"])
    record["wall_seconds"] = time.perf_counter() - start
    return record


def select_candidate(rows):
    valid = (row for row in rows if row["mean_macro_f1"] is not None)
    return max(valid, key=lambda row: row["mean_macro_f1"], default=None)


def search_reference(run, adapter, seeds, X_fit, y_fit, folds, directory, run_id):
    rows = []
    for index, strength in enumerate(run.trainer.C):
        trainer = replace(run.trainer, C=strength)
        results = [
            score_fold(adapter, trainer, run.partition, seeds, X_fit, y_fit, fold, number,
                       run.dataset.classes)
            for number, fold in enumerate(folds)
        ]
        average = None
        if all(result["status"] == "ok" for result in results):
            average = mean(result["macro_f1"] for result in results)
        rows.append({"index": index, "C": strength, "folds": results, "mean_macro_f1": average})

    rule = "highest_unrounded_mean_macro_f1_then_first_in_profile_order"
    write_json(directory / "candidates.json", {"rule": rule, "candidates": rows})
    winner = select_candidate(rows)
    if winner is None:
        raise ValueError("No candidate completed all inner folds")
    write_json(directory / "winner.json", {
        "run_id": run_id, "fit_ids_sha256": digest(X_fit.index.tolist()),
        "candidate_index": winner["index"], "mean_macro_f1": winner["mean_macro_f1"],
        "model_parameters": {"C": winner["C"], "max_iter": run.trainer.max_iter}, "rule": rule,
    })
    return replace(run.trainer, C=winner["C"])
