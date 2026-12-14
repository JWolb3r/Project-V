#!/usr/bin/env python3
"""Combine the 210 pipeline TOMLs with the dataset catalog."""

import argparse
import csv
import re
import shlex
import subprocess
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
CATALOG = ROOT / "profiles" / "datasets"
TEMPLATES = ROOT / "profiles" / "pipelines" / "templates"
DEFAULT_SPLIT = {"strategy": "stratified", "selection_fraction": 0.2,
                 "test_fraction": 0.2, "inner_folds": 3}


def load_toml(path):
    with path.open("rb") as stream:
        return tomllib.load(stream)


def records():
    templates = sorted(TEMPLATES.glob("p[0-9][0-9][0-9].toml"))
    if [p.stem for p in templates] != [f"p{i:03d}" for i in range(1, 211)]:
        raise ValueError("Expected exactly templates p001.toml through p210.toml")
    for dataset_path in sorted(CATALOG.glob("*.toml")):
        dataset = load_toml(dataset_path)
        if dataset["dataset"]["id"] != dataset_path.stem:
            raise ValueError(f"Dataset ID mismatch: {dataset_path}")
        for path in templates:
            template = load_toml(path)
            number = int(path.stem[1:])
            yield {
                "dataset": dataset_path.stem, "pipeline": path.stem,
                "person": (number - 1) % 3 + 1,
                "family": template["trainer"]["family"],
                "parties": template["partition"]["parties"],
                "strategy": template["partition"]["strategy"],
                "information": template["partition"]["information_distribution"],
                "unit": template["partition"]["partition_units"][0],
            }


def profile_text(row):
    dataset_path = CATALOG / (row["dataset"] + ".toml")
    catalog_text = dataset_path.read_text(encoding="utf-8")
    entry = tomllib.loads(catalog_text)
    template_text = (TEMPLATES / (row["pipeline"] + ".toml")).read_text(encoding="utf-8")
    template = tomllib.loads(template_text)
    # Copy the dataset section verbatim, including CSV and preprocessing tables.
    # Verify the result against the parsed catalog so future catalog changes cannot
    # silently pull unrelated tables into a materialized profile.
    match = re.search(r"(?m)^\[dataset\]\s*$", catalog_text)
    if match is None:
        raise ValueError(f"Missing dataset section in {dataset_path}")
    split = entry.get("split", DEFAULT_SPLIT)
    split_text = ("[split]\n" + f"strategy = {quote(split['strategy'])}\n"
                  + f"selection_fraction = {split['selection_fraction']}\n"
                  + f"test_fraction = {split['test_fraction']}\n"
                  + f"inner_folds = {split['inner_folds']}\n")
    result = template_text.rstrip() + "\n\n" + split_text + "\n" + catalog_text[match.start():]
    parsed = tomllib.loads(result)
    expected = {**template, "split": split, "dataset": entry["dataset"]}
    if parsed != expected:
        raise ValueError(f"Cannot safely compose {dataset_path} with {row['pipeline']}")
    return result


def quote(value):
    # TOML basic strings accept JSON string escaping.
    import json
    return json.dumps(value, ensure_ascii=False)


def materialize(row, output):
    text = profile_text(row)
    path = output / "profiles" / row["dataset"] / (row["pipeline"] + ".toml")
    path.parent.mkdir(parents=True, exist_ok=True)
    try:
        with path.open("x", encoding="utf-8", newline="\n") as stream:
            stream.write(text)
    except FileExistsError:
        if path.read_text(encoding="utf-8") != text:
            raise ValueError(f"Refusing to overwrite changed profile: {path}")
    return path


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("list", "validate", "materialize", "command", "run"))
    parser.add_argument("--dataset")
    parser.add_argument("--pipeline", help="Pipeline ID p001 through p210")
    parser.add_argument("--person", type=int, choices=(1, 2, 3))
    parser.add_argument("--all", action="store_true", help="Materialize all selected profiles")
    parser.add_argument("--data-root", type=Path, default=ROOT / "Data")
    parser.add_argument("--output", type=Path, default=ROOT / "outputs" / "study990")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    try:
        rows = [r for r in records() if (not args.dataset or r["dataset"] == args.dataset)
                and (not args.pipeline or r["pipeline"] == args.pipeline)
                and (not args.person or r["person"] == args.person)]
        if not rows:
            parser.error("No configurations match the selected filters")
        if args.action == "list":
            writer = csv.DictWriter(sys.stdout, fieldnames=rows[0].keys(), lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            return 0
        if args.action == "validate":
            from project_v.config import parse_profile
            for row in rows:
                parse_profile(tomllib.loads(profile_text(row)))
            print(f"Validated {len(rows)} complete profiles")
            return 0
        if args.action == "materialize":
            if len(rows) > 1 and not args.all:
                parser.error("Use --all to materialize multiple configurations")
            for row in rows:
                print(materialize(row, args.output.resolve()))
            return 0
        if len(rows) != 1:
            parser.error("command and run require a single --dataset and --pipeline")
        row, = rows
        profile_path = args.output.resolve() / "profiles" / row["dataset"] / (row["pipeline"] + ".toml")
        entry = load_toml(CATALOG / (row["dataset"] + ".toml"))
        directory = entry["data_directory"]
        if not isinstance(directory, str) or directory in ("", ".", "..") or Path(directory).name != directory:
            raise ValueError("Invalid dataset directory")
        cmd = [sys.executable, "-m", "project_v", "train", "--profile", str(profile_path),
               "--data-root", str(args.data_root.resolve() / directory),
               "--output", str(args.output.resolve() / "runs" / row["dataset"] / row["pipeline"]),
               "--resume"]
        if args.dry_run:
            cmd.append("--dry-run")
        if args.action == "command":
            print("# Run materialize for this dataset and pipeline first")
            print(shlex.join(cmd))
            return 0
        materialize(row, args.output.resolve())
        return subprocess.run(cmd, cwd=ROOT, check=False).returncode
    except (OSError, ValueError, KeyError) as exc:
        print(f"study: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.exit(main())
