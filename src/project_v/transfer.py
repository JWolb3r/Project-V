"""Locate the completed central selection for one exact run and split."""

from .artifacts import file_hash, read_json


def load_central_selection(output, reference_id, split, trainer):
    root = output / "runs" / reference_id
    for complete_path in sorted(root.glob("*/complete.json")):
        attempt = complete_path.parent
        complete = read_json(complete_path)
        if complete["run_id"] != reference_id or complete["attempt_id"] != attempt.name:
            raise ValueError("Central attempt identity mismatch")
        for name in ("split.json", "winner.json", "candidates.json"):
            if file_hash(attempt / name) != complete["sha256"].get(name):
                raise ValueError(f"Central selection checksum mismatch: {name}")
        winner = read_json(attempt / "winner.json")
        if read_json(attempt / "split.json") != split or winner["run_id"] != reference_id:
            raise ValueError("Central winner or split mismatch")
        params = winner["model_parameters"]
        index = winner["candidate_index"]
        if params != {"C": trainer.C[index], "max_iter": trainer.max_iter}:
            raise ValueError("Central winner differs from the planned candidate")
        return {
            "central_run_id": reference_id, "central_attempt_id": attempt.name,
            "central_winner_sha256": complete["sha256"]["winner.json"],
            "central_selection_table": (attempt / "candidates.json").relative_to(output).as_posix(),
            "central_model_parameters": params, "transfer_candidate_index": index,
        }
    raise ValueError(f"Run the central reference {reference_id} first in the same output directory")
