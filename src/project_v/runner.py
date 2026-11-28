import json
import os
import platform
import socket
import subprocess
import time
from contextlib import contextmanager
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from threadpoolctl import threadpool_info

from .artifacts import cached_local_model, digest, file_hash, publish_local_model, write_json
from .datasets import load_dataset
from .evaluation import evaluate
from .planning import environment
from .partitions import prepare_party_fit
from .registry import adapter_for
from .search import search_reference
from .specs import LocalTrainerSpec
from .splits import derive_seeds, get_or_create_split
from .views import feature_rows, labels_for, training_rows


def git_commit():
    try:
        return subprocess.run(
            ["git", "-C", str(Path(__file__).parent), "rev-parse", "HEAD"],
            capture_output=True, text=True, timeout=3, check=True,
        ).stdout.strip()
    except (OSError, subprocess.SubprocessError):
        return None


@contextmanager
def phase(directory, run_id, name):
    start = time.perf_counter()
    cpu_start = time.process_time()
    event = {
        "run_id": run_id, "attempt_id": directory.name, "phase": name,
        "started_utc": datetime.now(timezone.utc).isoformat(),
    }
    try:
        yield
        event["status"] = "ok"
    except Exception as exc:
        event.update(status="failed", error=f"{type(exc).__name__}: {exc}")
        raise
    finally:
        event.update(wall_seconds=time.perf_counter() - start, cpu_seconds=time.process_time() - cpu_start)
        with (directory / "events.jsonl").open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(event) + "\n")


def execute(run_id, run, identity, data_root, output):
    if environment() != identity:
        raise ValueError("Installed code or numerical environment differs from the manifest")
    directory = output / "runs" / run_id / uuid4().hex
    directory.mkdir(parents=True)
    seeds = derive_seeds(run.repeat)
    local = isinstance(run.trainer, LocalTrainerSpec)
    adapter = adapter_for(run.trainer.family)
    model_path = directory / "model.joblib"
    write_json(directory / "run.json", {
        "run_id": run_id, "attempt_id": directory.name, "spec": asdict(run),
        "seeds": seeds, "environment": identity, "git_commit": git_commit(),
        "host": socket.gethostname(), "platform": platform.platform(), "cpu": platform.processor(),
        "logical_cpus": os.cpu_count(), "threadpools": threadpool_info(),
        "protocol": None, "communication": "not_measured_local_simulation" if local else "not_applicable_central",
    })
    with phase(directory, run_id, "preparation"):
        dataset = load_dataset(run.dataset, data_root)
        split = get_or_create_split(dataset, run.split, seeds, output)
        write_json(directory / "split.json", split)
        parts = split["parts"]
        X_fit, y_fit = training_rows(dataset, parts["fit"])
    trainer = run.trainer
    searching = isinstance(trainer.C, tuple)
    if searching:
        with phase(directory, run_id, "search"):
            trainer = search_reference(run, adapter, seeds, X_fit, y_fit, parts["folds"], directory, run_id)
    if local:
        with phase(directory, run_id, "partition"):
            mapping, block, local_scaler = prepare_party_fit(
                adapter, X_fit, run.partition, trainer.party, seeds["partition"],
            )
            manifest = mapping.manifest()
            manifest.update(dataset_id=run.dataset.id, dataset_version=run.dataset.version,
                            data_sha256=run.dataset.sha256, fit_ids_sha256=digest(parts["fit"]))
            write_json(directory / "partition.json", manifest)
            fit_spec = {
                "version": 1, "dataset": asdict(run.dataset), "fit_ids_sha256": manifest["fit_ids_sha256"],
                "environment": identity, "trainer": asdict(trainer), "model_seed": seeds["model"],
                "features": block.columns.tolist(), "label_holder": run.partition.label_holder,
            }
            fit_id = digest(fit_spec)
    with phase(directory, run_id, "fit"):
        if local:
            reused = cached_local_model(output, fit_id, model_path)
            if reused:
                model, _ = adapter.load_model(model_path)
            else:
                model = adapter.fit_local_model(trainer, seeds["model"], block, y_fit, local_scaler)
                adapter.save_model(model, run.dataset.classes, model_path)
                publish_local_model(output, fit_id, model_path)
            write_json(directory / "fit.json", {
                "fit_id": fit_id, "spec": fit_spec, "reused": reused,
                "label_access": "holder" if run.trainer.arm == "label_holder_local" else "released_fit_labels",
            })
        else:
            model = adapter.fit_model(trainer, seeds["model"], X_fit, y_fit)
    with phase(directory, run_id, "inference"):
        features = feature_rows(dataset, parts["test"])
        if local:
            features = features.loc[:, mapping.party_columns(run.trainer.party)]
        scores = adapter.predict_scores(model, features, run.dataset.classes)
    with phase(directory, run_id, "evaluation"):
        metrics, predictions = evaluate(scores, labels_for(dataset, parts["test"]), run.dataset.classes)
    with phase(directory, run_id, "persistence"):
        if not local:
            adapter.save_model(model, run.dataset.classes, model_path)
        write_json(directory / "metrics.json", metrics)
        predictions.to_csv(directory / "predictions.csv", index_label="sample_id")
    filenames = ("run.json", "split.json", "events.jsonl", "metrics.json", "model.joblib", "predictions.csv")
    if local:
        filenames += ("partition.json", "fit.json")
    if searching:
        filenames += ("candidates.json", "winner.json")
    write_json(directory / "complete.json", {
        "run_id": run_id, "attempt_id": directory.name,
        "sha256": {name: file_hash(directory / name) for name in filenames},
    })
    return directory
