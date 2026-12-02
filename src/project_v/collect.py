"""Reconcile tower output directories against the frozen manifest."""

import csv
import json
from collections import defaultdict
from dataclasses import asdict
from pathlib import Path

from .artifacts import digest, file_hash, read_json, write_json
from .completion import verify_attempt
from .registry import TRANSFER_ARMS
from .specs import uses_search


def result_digest(directory, checksums):
    # Compare scientific outputs independently of host, timing and attempt IDs.
    result = {}
    for name in sorted(checksums):
        if name.endswith(".csv"):
            with (directory / name).open(encoding="utf-8", newline="") as stream:
                rows = list(csv.DictReader(stream))
            result[name] = sorted(rows, key=lambda row: row["sample_id"])
        elif name == "partition.json":
            partition = read_json(directory / name)
            if "metrics" in partition:
                partition["metrics"] = {
                    key: value for key, value in partition["metrics"].items()
                    if key not in {"partition_seconds", "statistics_cache_hit"}
                    and not key.startswith("partition_memory_")
                }
            result[name] = partition
        elif name in {"winner.json", "metrics.json", "fusion.json", "split.json"}:
            result[name] = read_json(directory / name)
        elif name == "pairing.json":
            result[name] = read_json(directory / name)["model_parameters"]
    return digest(result)


def phase_events(directory):
    path = directory / "events.jsonl"
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as stream:
        events = [json.loads(line) for line in stream if line.strip()]
    if any(not isinstance(event, dict) for event in events):
        raise ValueError("Invalid phase event")
    return events


def partition_identity(directory, run):
    partition = read_json(directory / "partition.json")
    split = read_json(directory / "split.json")
    fold_assignments = None
    if uses_search(run.trainer) and run.trainer.arm not in TRANSFER_ARMS:
        candidates = read_json(directory / "candidates.json")["candidates"]
        fold_assignments = []
        for candidate in candidates:
            assignments = [[fold["fit_ids_sha256"], fold["validation_ids_sha256"], fold["assignment_sha256"]]
                           for fold in candidate["folds"]]
            if not assignments or len(assignments) != len(split["parts"]["folds"]):
                return None
            if fold_assignments and assignments != fold_assignments:
                return None
            fold_assignments = assignments
        if not fold_assignments:
            return None
    return digest({
        "dataset": asdict(run.dataset), "split": split["ids_sha256"],
        "label_holder": partition["label_holder"], "parties": partition["parties"],
        "columns": partition["columns"], "origins": partition["origins"], "owners": partition["owners"],
        "fold_assignments": fold_assignments,
    })


def collect(runs, identity, manifest, inputs, output):
    roots = sorted({Path(root).resolve() for root in inputs})
    attempts, costs, unexpected = [], [], []
    groups = defaultdict(list)
    counted = set()
    for root in roots:
        if not root.is_dir():
            raise ValueError(f"Input directory does not exist: {root}")
        for run_dir in sorted((root / "runs").glob("*")):
            if not run_dir.is_dir():
                continue
            key = run_dir.name
            if key not in runs:
                unexpected.append(str(run_dir))
                continue
            for directory in sorted(p for p in run_dir.iterdir() if p.is_dir()):
                row = {"run_id": key, "attempt_id": directory.name, "directory": str(directory)}
                attempts.append(row)
                complete = (directory / "complete.json").exists()
                try:
                    if complete:
                        record = verify_attempt(directory, key, runs[key], identity)
                        fingerprint = result_digest(directory, record["sha256"])
                    events = phase_events(directory)
                    if not complete:
                        failure = next((e for e in events if e.get("status") == "failed"), None)
                        row["status"] = "failed" if failure else "incomplete"
                        if failure:
                            row["error"] = failure.get("error")
                        continue
                    meta = read_json(directory / "run.json")
                    if "partition.json" in record["sha256"]:
                        row["partition_identity"] = partition_identity(directory, runs[key])
                    row.update(status="verified", result_sha256=fingerprint, host=meta["host"])
                    groups[key].append(row)
                    # Copies of one completed attempt carry the same measured costs.
                    cost_id = (key, directory.name, record["sha256"]["events.jsonl"], meta["host"])
                    if cost_id not in counted:
                        costs.extend({**event, "host": meta["host"], "directory": str(directory)}
                                     for event in events)
                        counted.add(cost_id)
                except (OSError, ValueError, KeyError, TypeError, csv.Error) as exc:
                    row.update(status="damaged" if complete else "incomplete", error=str(exc))
    results = []
    equivalent = defaultdict(list)
    for key in sorted(runs):
        valid = groups[key]
        variants = sorted({row["result_sha256"] for row in valid})
        status = "complete"
        if not valid:
            status = "missing"
        elif len(variants) > 1:
            status = "conflict"
        if status == "complete":
            identities = {row.get("partition_identity") for row in valid}
            if len(identities) == 1 and None not in identities:
                equivalent[identities.pop()].append(key)
        results.append({"run_id": key, "arm": runs[key].trainer.arm, "status": status,
                        "verified_copies": len(valid), "duplicate_copies": len(valid) - len(variants),
                        "distinct_results": len(variants),
                        "representative": valid[0]["directory"] if status == "complete" else None})
    partition_groups = [
        {"partition_identity": fingerprint, "representative_run_id": keys[0], "run_ids": keys}
        for fingerprint, keys in sorted(equivalent.items())
        if len({digest(asdict(runs[key].partition)) for key in keys}) > 1
    ]
    report = {"manifest_sha256": file_hash(manifest), "inputs": [str(root) for root in roots],
              "runs": results, "attempts": attempts, "costs": costs, "unexpected": unexpected,
              "equivalent_partitions": partition_groups}
    write_json(output / "collection.json", report)
    return report
