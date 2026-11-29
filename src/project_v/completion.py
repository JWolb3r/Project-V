"""Completion records shared by publication, resume and dependency lookup."""

from dataclasses import asdict, replace
from uuid import UUID

from .artifacts import digest, file_hash, read_json, write_json
from .planning import run_id as planned_id
from .registry import PAIRED_ARMS
from .specs import LocalTrainerSpec, PartitionSpec


def central_reference(run):
    return replace(run, trainer=replace(run.trainer, arm="central"), partition=PartitionSpec())


def required_files(run):
    trainer = run.trainer
    names = {"run.json", "split.json", "events.jsonl"}
    if isinstance(getattr(trainer, "C", None), tuple) and trainer.arm != "vertical_transfer":
        names.update(("candidates.json", "winner.json"))
    if trainer.arm != "central":
        names.add("partition.json")
    if trainer.arm in PAIRED_ARMS:
        names.add("pairing.json")
    if isinstance(trainer, LocalTrainerSpec):
        names.add("fit.json")
    elif trainer.arm == "party_local":
        names.add("fusion.json")
        for party in range(run.partition.parties):
            names.update(f"parties/{party}/{name}" for name in ("fit.json", "model.joblib", "scores.csv"))
        return names
    return names | {"model.joblib", "metrics.json", "predictions.csv"}


def publish_completion(directory, run_id, run):
    checksums = {name: file_hash(directory / name) for name in sorted(required_files(run))}
    write_json(directory / "complete.json", {
        "run_id": run_id, "attempt_id": directory.name, "sha256": checksums,
    })


def verify_attempt(directory, run_id, run, identity):
    record = read_json(directory / "complete.json")
    if (not isinstance(record, dict) or record.get("run_id") != run_id
            or record.get("attempt_id") != directory.name):
        raise ValueError("Attempt identity mismatch")
    checksums = record.get("sha256")
    if not isinstance(checksums, dict) or set(checksums) != required_files(run):
        raise ValueError("Incomplete artifact inventory")
    for name, expected in checksums.items():
        if file_hash(directory / name) != expected:
            raise ValueError(f"Artifact checksum mismatch: {name}")
    meta = read_json(directory / "run.json")
    if (not isinstance(meta, dict) or meta.get("run_id") != run_id
            or meta.get("attempt_id") != directory.name or meta.get("environment") != identity
            or digest(meta.get("spec")) != digest(asdict(run))):
        raise ValueError("Run metadata differs from manifest")
    if run.trainer.arm in PAIRED_ARMS:
        pairing = read_json(directory / "pairing.json")
        reference = central_reference(run)
        reference_id = planned_id(reference, identity)
        attempt_id = pairing.get("central_attempt_id") if isinstance(pairing, dict) else None
        if not isinstance(attempt_id, str) or UUID(attempt_id).hex != attempt_id:
            raise ValueError("Invalid central attempt ID")
        central = directory.parent.parent / reference_id / attempt_id
        source = verify_attempt(central, reference_id, reference, identity)
        if (pairing.get("central_run_id") != reference_id
                or pairing.get("central_winner_sha256") != source["sha256"]["winner.json"]):
            raise ValueError("Central selection reference mismatch")
    return record


def find_attempt(output, run_id, run, identity, *, required=False):
    root = output / "runs" / run_id
    last_error = None
    for marker in sorted(root.glob("*/complete.json")):
        try:
            record = verify_attempt(marker.parent, run_id, run, identity)
        except (FileNotFoundError, ValueError) as exc:
            last_error = exc
            continue
        return marker.parent, record
    if required:
        if last_error is not None:
            raise ValueError(f"No valid attempt for {run_id}: {last_error}") from last_error
        raise ValueError(f"Run the central reference {run_id} first in the same output directory")
    return None
