"""Reconcile tower output directories against the frozen manifest."""

import csv
import json
from collections import defaultdict
from pathlib import Path

from .artifacts import digest, file_hash, read_json, write_json
from .completion import verify_attempt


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
                    if key not in {"partition_seconds", "partition_memory_bytes", "statistics_cache_hit"}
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
    for key in sorted(runs):
        valid = groups[key]
        variants = sorted({row["result_sha256"] for row in valid})
        status = "complete"
        if not valid:
            status = "missing"
        elif len(variants) > 1:
            status = "conflict"
        results.append({"run_id": key, "arm": runs[key].trainer.arm, "status": status,
                        "verified_copies": len(valid), "duplicate_copies": len(valid) - len(variants),
                        "distinct_results": len(variants),
                        "representative": valid[0]["directory"] if status == "complete" else None})
    report = {"manifest_sha256": file_hash(manifest), "inputs": [str(root) for root in roots],
              "runs": results, "attempts": attempts, "costs": costs, "unexpected": unexpected}
    write_json(output / "collection.json", report)
    return report
