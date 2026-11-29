"""Post-hoc paired metrics for the frozen Wisconsin plaintext LR pilot."""

from collections import defaultdict
from pathlib import Path
import sys

import pandas as pd
from sklearn.metrics import accuracy_score, f1_score

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src"))

from project_v.artifacts import file_hash, read_json
from project_v.config import load_profile
from project_v.planning import read_manifest
from project_v.report import pilot_report

PILOT = ROOT / "outputs" / "wisconsin-pilot-20261129"


def load_seed_frames(report):
    frames = defaultdict(dict)
    keys = defaultdict(dict)
    for pair in report["pairs"]:
        if (pair["arm"], pair["reference"]) == ("vertical_transfer", "central"):
            keys[pair["seed"]]["central"] = pair["reference_id"]
            keys[pair["seed"]]["transfer"] = pair["run_id"]
        if (pair["arm"], pair["reference"]) == ("vertical_hpo", "vertical_transfer"):
            keys[pair["seed"]]["hpo"] = pair["run_id"]
    for seed, arms in keys.items():
        for arm, key in arms.items():
            record = report["runs"][key]
            directory = Path(record["directory"])
            assert file_hash(directory / "predictions.csv") == record["prediction_sha256"]
            frame = pd.read_csv(directory / "predictions.csv", dtype={"sample_id": str})
            frames[seed][arm] = frame.sort_values("sample_id").set_index("sample_id")
    return frames, keys


def main():
    report_path = PILOT / "report" / "pilot_report.json"
    report = read_json(report_path)
    frames, keys = load_seed_frames(report)
    truth = pd.read_csv(ROOT / "Data" / "BreastCancerWisconsin" / "data.csv", dtype={"id": str})
    truth = truth.set_index("id").diagnosis
    summary = []
    for seed, arms in sorted(frames.items()):
        reference = arms["central"]
        for arm, frame in arms.items():
            assert frame.index.is_unique and frame.index.equals(reference.index)
            assert frame.true_label.equals(reference.true_label)
            assert frame.true_label.equals(truth.loc[frame.index])
            macro = f1_score(frame.true_label, frame.predicted_label, average="macro")
            accuracy = accuracy_score(frame.true_label, frame.predicted_label)
            assert macro >= 0.95 and 0.95 <= accuracy <= 1
            if arm != "central":
                pd.testing.assert_series_equal(reference.predicted_label, frame.predicted_label)
            summary.append((seed, arm, len(frame), macro, accuracy))
    assert len(summary) == 15
    profile = load_profile(ROOT / "profiles" / "pilot.toml")
    runs, identity = read_manifest(PILOT / "manifest.json")
    pilot_report(runs, identity, PILOT / "manifest.json", [PILOT], PILOT / "report")
    assert read_json(report_path) == report
    for seed in sorted(frames):
        print(seed, summary[3 * sorted(frames).index(seed):3 * sorted(frames).index(seed) + 3])


if __name__ == "__main__":
    main()
