import json
import os
import platform
import socket
import subprocess
import time
from contextlib import contextmanager
from dataclasses import asdict, replace
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from threadpoolctl import threadpool_info

from .artifacts import cached_local_model, digest, file_hash, publish_local_model, write_json
from .datasets import load_dataset
from .evaluation import evaluate, validate_probabilities
from .fusion import fit_fusion
from .planning import environment, run_id as planned_id
from .transfer import load_central_selection
from .partitions import prepare_partition
from .registry import PAIRED_ARMS, VERTICAL_ARMS, adapter_for
from .search import search_reference
from .specs import PartitionSpec, LocalTrainerSpec, party_trainer
from .splits import derive_seeds, get_or_create_split
from .trainers.vertical import fit_vertical
from .views import party_blocks, feature_rows, labels_for, training_rows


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


def save_party_fit(output, directory, adapter, trainer, block, labels, scaler, run, identity, model_seed):
    spec = {
        "version": 1, "dataset": asdict(run.dataset), "fit_ids_sha256": digest(labels.index.tolist()),
        "environment": identity, "trainer": asdict(trainer), "model_seed": model_seed,
        "features": block.columns.tolist(), "label_holder": run.partition.label_holder,
    }
    fit_id = digest(spec)
    path = directory / "model.joblib"
    reused = cached_local_model(output, fit_id, path)
    if reused:
        model, _ = adapter.load_model(path)
    else:
        local_scaler = adapter.local_preparation(scaler, block.columns)
        model = adapter.fit_local_model(trainer, model_seed, block, labels, local_scaler)
        adapter.save_model(model, run.dataset.classes, path)
        publish_local_model(output, fit_id, path)
    write_json(directory / "fit.json", {
        "fit_id": fit_id, "spec": spec, "reused": reused,
        "label_access": "holder" if trainer.party == spec["label_holder"] else "released_fit_labels",
    })
    return model, fit_id


def save_selection_scores(adapter, model, features, classes, party, fit_id, path):
    scores = adapter.predict_scores(model, features, classes)
    if not scores.index.equals(features.index):
        raise ValueError("Selection score IDs differ from the split")
    validate_probabilities(scores, classes)
    table = scores.add_prefix("score_")
    table.insert(0, "model_id", fit_id)
    table.insert(0, "party", party)
    table.to_csv(path, index_label="sample_id")
    return scores


def execute(run_id, run, identity, data_root, output):
    if environment() != identity:
        raise ValueError("Installed code or numerical environment differs from the manifest")
    directory = output / "runs" / run_id / uuid4().hex
    directory.mkdir(parents=True)
    seeds = derive_seeds(run.repeat)
    local = run.trainer.arm != "central"
    vertical = run.trainer.arm in VERTICAL_ARMS
    joint = local and not vertical and not isinstance(run.trainer, LocalTrainerSpec)
    adapter = adapter_for(run.trainer.family)
    model_path = directory / "model.joblib"
    write_json(directory / "run.json", {
        "run_id": run_id, "attempt_id": directory.name, "spec": asdict(run),
        "seeds": seeds, "environment": identity, "git_commit": git_commit(),
        "host": socket.gethostname(), "platform": platform.platform(), "cpu": platform.processor(),
        "logical_cpus": os.cpu_count(), "threadpools": threadpool_info(),
        "protocol": "vertical_lr_plaintext" if vertical else None, "communication": "not_measured_local_simulation" if local else "not_applicable_central",
    })
    with phase(directory, run_id, "preparation"):
        dataset = load_dataset(run.dataset, data_root)
        split = get_or_create_split(dataset, run.split, seeds, output)
        write_json(directory / "split.json", split)
        parts = split["parts"]
        X_fit, y_fit = training_rows(dataset, parts["fit"])
    trainer = run.trainer
    pairing = None
    if trainer.arm in PAIRED_ARMS:
        reference = replace(run, trainer=replace(trainer, arm="central"), partition=PartitionSpec())
        reference_id = planned_id(reference, identity)
        with phase(directory, run_id, "central_selection"):
            pairing = load_central_selection(output, reference_id, split, trainer)
            paired_run = replace(run, trainer=replace(trainer, arm="vertical_hpo"))
            pairing.update(pair_id=planned_id(paired_run, identity), variant=trainer.arm,
                           folds_sha256=digest(parts["folds"]), protocol="vertical_lr_plaintext",
                           protocol_parameters={})
            if trainer.arm == "vertical_transfer":
                trainer = replace(trainer, **pairing["central_model_parameters"])
    searching = isinstance(trainer.C, tuple)
    if searching:
        with phase(directory, run_id, "search"):
            trainer = search_reference(run, adapter, seeds, X_fit, y_fit, parts["folds"], directory, run_id)
    filenames = ["run.json", "split.json", "events.jsonl"]
    if searching:
        filenames.extend(["candidates.json", "winner.json"])
    if local:
        with phase(directory, run_id, "partition"):
            mapping, blocks, scaler = prepare_partition(adapter, X_fit, run.partition, seeds["partition"])
            manifest = mapping.manifest()
            manifest.update(dataset_id=run.dataset.id, dataset_version=run.dataset.version,
                            data_sha256=run.dataset.sha256, fit_ids_sha256=digest(parts["fit"]))
            write_json(directory / "partition.json", manifest)
            filenames.append("partition.json")
            if pairing is not None:
                pairing.update(assignment_sha256=manifest["assignment_sha256"],
                               evaluated_candidates=len(run.trainer.C) if searching else 0,
                               model_parameters={"C": trainer.C, "max_iter": trainer.max_iter},
                               selection_table="candidates.json" if searching else pairing["central_selection_table"])
                write_json(directory / "pairing.json", pairing)
                filenames.append("pairing.json")
    with phase(directory, run_id, "fit"):
        if vertical:
            model = fit_vertical(trainer, blocks, y_fit, run.dataset.classes, mapping, scaler)
        elif local:
            party_models = {}
            for party in (range(run.partition.parties) if joint else [trainer.party]):
                individual = party_trainer(trainer, party, run.partition.label_holder)
                relative = Path("parties", str(party)) if joint else Path()
                destination = directory / relative
                destination.mkdir(parents=True, exist_ok=True)
                model, fit_id = save_party_fit(output, destination, adapter, individual, blocks[party],
                                               y_fit, scaler, run, identity, seeds["model"])
                party_models[party] = (model, fit_id, relative)
                filenames.extend((relative / name).as_posix() for name in ("fit.json", "model.joblib"))
        else:
            model = adapter.fit_model(trainer, seeds["model"], X_fit, y_fit)
    if joint:
        with phase(directory, run_id, "selection_scores"):
            features = feature_rows(dataset, parts["selection"])
            party_scores = {}
            for party, (model, fit_id, relative) in party_models.items():
                filename = (relative / "scores.csv").as_posix()
                party_scores[party] = save_selection_scores(
                    adapter, model, features.loc[:, mapping.party_columns(party)],
                    run.dataset.classes, party, fit_id, directory / filename,
                )
                filenames.append(filename)
        with phase(directory, run_id, "fusion"):
            model_ids = {party: fit_id for party, (_, fit_id, _) in party_models.items()}
            labels = labels_for(dataset, parts["selection"])
            states = fit_fusion(party_scores, model_ids, labels, run.dataset.classes)
            write_json(directory / "fusion.json", {
                "version": 1, "run_id": run_id, "selection_ids_sha256": digest(parts["selection"]),
                "rules": {state["rule"]: state for state in states},
            })
            filenames.append("fusion.json")
    else:
        with phase(directory, run_id, "inference"):
            features = feature_rows(dataset, parts["test"])
            if vertical:
                scores = model.predict_blocks(party_blocks(features, mapping))
            else:
                if local:
                    features = features.loc[:, mapping.party_columns(trainer.party)]
                scores = adapter.predict_scores(model, features, run.dataset.classes)
        with phase(directory, run_id, "evaluation"):
            metrics, predictions = evaluate(scores, labels_for(dataset, parts["test"]), run.dataset.classes)
        with phase(directory, run_id, "persistence"):
            if not local or vertical:
                adapter.save_model(model, run.dataset.classes, model_path)
                filenames.append("model.joblib")
            write_json(directory / "metrics.json", metrics)
            predictions.to_csv(directory / "predictions.csv", index_label="sample_id")
            filenames.extend(["metrics.json", "predictions.csv"])
    write_json(directory / "complete.json", {
        "run_id": run_id, "attempt_id": directory.name,
        "sha256": {name: file_hash(directory / name) for name in filenames},
    })
    return directory
