"""Locate the completed central selection for one exact run and split."""

from .artifacts import read_json
from .completion import find_attempt


def load_central_selection(output, reference_id, reference, identity, split, trainer):
    attempt, complete = find_attempt(output, reference_id, reference, identity, required=True)
    winner = read_json(attempt / "winner.json")
    if read_json(attempt / "split.json") != split or winner["run_id"] != reference_id:
        raise ValueError("Central winner or split mismatch")
    params = winner["model_parameters"]
    index = winner["candidate_index"]
    expected = (trainer.candidates[index] if hasattr(trainer, "candidates") else
                {"C": trainer.C[index], "max_iter": trainer.max_iter})
    if params != expected:
        raise ValueError("Central winner differs from the planned candidate")
    return {
        "central_run_id": reference_id, "central_attempt_id": attempt.name,
        "central_winner_sha256": complete["sha256"]["winner.json"],
        "central_selection_table": (attempt / "candidates.json").relative_to(output).as_posix(),
        "central_model_parameters": params, "transfer_candidate_index": index,
    }
