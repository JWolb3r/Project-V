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

from .artifacts import file_hash, write_json
from .datasets import load_dataset
from .evaluation import evaluate
from .planning import environment
from .splits import derive_seeds, get_or_create_split
from .trainers.sklearn import fit_model, predict_scores, save_model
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
    write_json(directory / "run.json", {
        "run_id": run_id, "attempt_id": directory.name, "spec": asdict(run),
        "seeds": seeds, "environment": identity, "git_commit": git_commit(),
        "host": socket.gethostname(), "platform": platform.platform(), "cpu": platform.processor(),
        "logical_cpus": os.cpu_count(), "threadpools": threadpool_info(),
        "protocol": None, "communication": "not_applicable_central",
    })
    with phase(directory, run_id, "preparation"):
        dataset = load_dataset(run.dataset, data_root)
        split = get_or_create_split(dataset, run.split, seeds, output)
        write_json(directory / "split.json", split)
        parts = split["parts"]
        X_fit, y_fit = training_rows(dataset, parts["fit"])
    with phase(directory, run_id, "fit"):
        model = fit_model(run.trainer, seeds["model"], X_fit, y_fit)
    with phase(directory, run_id, "inference"):
        scores = predict_scores(model, feature_rows(dataset, parts["test"]), run.dataset.classes)
    with phase(directory, run_id, "evaluation"):
        metrics, predictions = evaluate(scores, labels_for(dataset, parts["test"]), run.dataset.classes)
    with phase(directory, run_id, "persistence"):
        save_model(model, run.dataset.classes, directory / "model.joblib")
        write_json(directory / "metrics.json", metrics)
        predictions.to_csv(directory / "predictions.csv", index_label="sample_id")
    filenames = ("run.json", "split.json", "events.jsonl", "metrics.json", "model.joblib", "predictions.csv")
    write_json(directory / "complete.json", {
        "run_id": run_id, "attempt_id": directory.name,
        "sha256": {name: file_hash(directory / name) for name in filenames},
    })
    return directory
