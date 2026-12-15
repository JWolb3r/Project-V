#!/usr/bin/env python3
"""Combine the 210 pipeline TOMLs with the dataset catalog."""

import argparse
import csv
import json
import os
import re
import shlex
import subprocess
import sys
import tomllib
from concurrent.futures import FIRST_COMPLETED, ThreadPoolExecutor, wait
from pathlib import Path
from statistics import mean, stdev
from time import perf_counter
from uuid import uuid4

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


THREAD_VARS = ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
               "BLIS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS")


def child_environment():
    env = os.environ.copy()
    env.update({key: "1" for key in THREAD_VARS})
    env["PYTHONIOENCODING"] = "utf-8"
    return env


def run_command(row, data_root, output, dry_run=False):
    profile_path = output / "profiles" / row["dataset"] / (row["pipeline"] + ".toml")
    entry = load_toml(CATALOG / (row["dataset"] + ".toml"))
    directory = entry["data_directory"]
    if not isinstance(directory, str) or directory in ("", ".", "..") or Path(directory).name != directory:
        raise ValueError("Invalid dataset directory")
    data_dir = data_root / directory
    run_dir = output / "runs" / row["dataset"] / row["pipeline"]
    cmd = [sys.executable, "-m", "project_v", "train", "--profile", str(profile_path),
           "--data-root", str(data_dir), "--output", str(run_dir), "--resume"]
    if dry_run:
        cmd.append("--dry-run")
    return cmd, data_dir, run_dir


def summarize_metrics(row, report, expected_seeds):
    groups = {}
    seen = set()
    for run in report["runs"].values():
        if run["status"] != "complete":
            raise ValueError("Benchmark report contains an incomplete or conflicting run")
        if not run["results"]:
            raise ValueError("Complete run has no evaluation results")
        for result in run["results"]:
            party = run["trainer"].get("party")
            key = (run["arm"], party, result["rule"])
            seed = run["seed"]
            if seed not in expected_seeds or (key, seed) in seen:
                raise ValueError("Unexpected or duplicate seed for comparison arm")
            seen.add((key, seed))
            groups.setdefault(key, []).append(result["metrics"])
    if not groups:
        raise ValueError("No metrics in benchmark report")
    summaries = []
    for (arm, party, rule), metrics in groups.items():
        summary = {**row, "arm": arm, "party": party, "rule": rule,
                   "completed_seeds": len(metrics), "expected_seeds": len(expected_seeds),
                   "complete": len(metrics) == len(expected_seeds)}
        for name in ("macro_f1", "accuracy"):
            values = [float(item[name]) for item in metrics]
            summary[name + "_mean"] = mean(values)
            summary[name + "_sd"] = stdev(values) if len(values) > 1 else None
        summaries.append(summary)
    return summaries


def run_configuration(row, data_root, output, batch_dir):
    started = perf_counter()
    log = batch_dir / "logs" / row["dataset"] / (row["pipeline"] + ".log")
    log.parent.mkdir(parents=True, exist_ok=True)
    status = {**row, "status": "failed", "error": "", "log": str(log)}
    try:
        cmd, data_dir, run_dir = run_command(row, data_root, output)
        profile = materialize(row, output)
        seeds = load_toml(profile)["repeats"]
        with log.open("w", encoding="utf-8") as stream:
            code = subprocess.run(cmd, cwd=ROOT, env=child_environment(),
                                  stdout=stream, stderr=subprocess.STDOUT, check=False).returncode
        if code:
            raise RuntimeError(f"train exited with code {code}")
        # The existing train CLI prints the exact manifest it just used.
        manifests = [Path(line[len("Manifest: "):].strip())
                     for line in log.read_text(encoding="utf-8", errors="replace").splitlines()
                     if line.startswith("Manifest: ")]
        if len(manifests) != 1 or manifests[0].resolve().parent != (run_dir / "manifests").resolve():
            raise ValueError("Cannot identify the manifest produced by train")
        manifest = manifests[0]
        if not manifest.is_file():
            raise ValueError("Training manifest is missing")
        report_dir = batch_dir / "reports" / row["dataset"] / row["pipeline"]
        cmd = [sys.executable, "-m", "project_v", "benchmark-report",
               "--manifest", str(manifest), "--inputs", str(run_dir),
               "--out", str(report_dir), "--data-root", str(data_dir)]
        with log.open("a", encoding="utf-8") as stream:
            code = subprocess.run(cmd, cwd=ROOT, env=child_environment(),
                                  stdout=stream, stderr=subprocess.STDOUT, check=False).returncode
        if code:
            raise RuntimeError(f"benchmark-report exited with code {code}")
        report = json.loads((report_dir / "benchmark_report.json").read_text(encoding="utf-8"))
        summaries = summarize_metrics(row, report, seeds)
        status.update(status="complete", report=str(report_dir / "benchmark_report.json"))
        return status, summaries
    except Exception as exc:
        status["error"] = f"{type(exc).__name__}: {exc}"
        return status, []
    finally:
        status["wall_seconds"] = perf_counter() - started


def schedule(rows, workers, execute):
    # Threads merely supervise independent Python child processes. Each child
    # runs one configuration sequentially, including all its seeds and arms.
    # A bounded queue avoids submitting all 2,310 configurations at once.
    iterator = iter(rows)
    with ThreadPoolExecutor(max_workers=workers) as pool:
        pending = set()
        for _ in range(workers):
            row = next(iterator, None)
            if row is not None:
                pending.add(pool.submit(execute, row))
        while pending:
            done, pending = wait(pending, return_when=FIRST_COMPLETED)
            for future in done:
                yield future.result()
                row = next(iterator, None)
                if row is not None:
                    pending.add(pool.submit(execute, row))


def save_csv(path, rows):
    fields = list(dict.fromkeys(key for row in rows for key in row))
    temp = path.with_suffix(".tmp")
    with temp.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        if fields:
            writer.writeheader()
            writer.writerows(rows)
    temp.replace(path)


def run_batch(rows, args):
    output = args.output.resolve()
    data_root = args.data_root.resolve()
    if args.dry_run:
        for row in rows:
            cmd, _, _ = run_command(row, data_root, output, dry_run=True)
            print(shlex.join(cmd))
        print(f"Planned {len(rows)} configurations; no training or files written")
        return 0
    batch_dir = output / "batches" / uuid4().hex
    batch_dir.mkdir(parents=True)
    statuses, metrics = [], []
    print(f"Batch: {batch_dir} | {len(rows)} configurations | {args.workers} workers", flush=True)
    started = perf_counter()
    for status, summaries in schedule(
            rows, args.workers, lambda row: run_configuration(row, data_root, output, batch_dir)):
        statuses.append(status)
        metrics.extend(summaries)
        save_csv(batch_dir / "status.csv", statuses)
        save_csv(batch_dir / "summary.csv", metrics)
        print(f"[{len(statuses)}/{len(rows)}] {status['dataset']} {status['pipeline']} "
              f"{status['status']} ({status['wall_seconds']:.1f}s)", flush=True)
        if status["error"]:
            print(f"  {status['error']} | {status['log']}", flush=True)
    failed = sum(status["status"] != "complete" for status in statuses)
    print(f"Completed {len(statuses)-failed}/{len(rows)} configurations; "
          f"{failed} failed; wall time {perf_counter()-started:.1f}s", flush=True)
    return int(failed != 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("list", "validate", "materialize", "command", "run"))
    parser.add_argument("--dataset")
    parser.add_argument("--pipeline", help="Pipeline ID p001 through p210")
    parser.add_argument("--person", type=int, choices=(1, 2, 3))
    parser.add_argument("--all", action="store_true", help="Materialize or run all selected profiles")
    parser.add_argument("--from", dest="first", type=int, default=1, help="First pipeline number (inclusive)")
    parser.add_argument("--to", dest="last", type=int, default=210, help="Last pipeline number (inclusive)")
    parser.add_argument("--workers", type=int, default=1, help="Maximum concurrent configuration processes")
    parser.add_argument("--data-root", type=Path, default=ROOT / "Data")
    parser.add_argument("--output", type=Path, default=ROOT / "outputs" / "study990")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()
    if not 1 <= args.first <= args.last <= 210:
        parser.error("Expected 1 <= --from <= --to <= 210")
    if args.workers < 1:
        parser.error("--workers must be positive")
    try:
        rows = [r for r in records() if (not args.dataset or r["dataset"] == args.dataset)
                and (not args.pipeline or r["pipeline"] == args.pipeline)
                and (not args.person or r["person"] == args.person)
                and args.first <= int(r["pipeline"][1:]) <= args.last]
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
        if args.action == "run" and args.all:
            return run_batch(rows, args)
        if len(rows) != 1:
            parser.error("command and run require a single configuration, or run --all")
        if args.workers != 1:
            parser.error("Use run --all with --workers")
        row, = rows
        cmd, _, _ = run_command(row, args.data_root.resolve(), args.output.resolve(), args.dry_run)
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
