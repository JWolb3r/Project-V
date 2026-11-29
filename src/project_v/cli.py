import argparse
import csv
import sys
from importlib.metadata import PackageNotFoundError
from pathlib import Path

from .config import load_profile
from .planning import read_manifest, shard_ids, write_manifest


def main(argv=None):
    parser = argparse.ArgumentParser(prog="project_v", description="Project V experiment runner")
    commands = parser.add_subparsers(dest="command", required=True)
    plan = commands.add_parser("plan", help="Freeze an experiment profile into a manifest")
    plan.add_argument("--profile", type=Path, required=True)
    plan.add_argument("--out", type=Path, required=True)
    listing = commands.add_parser("list", help="List matching runs from a frozen manifest")
    listing.add_argument("--manifest", type=Path, required=True)
    listing.add_argument("--dataset")
    listing.add_argument("--family")
    listing.add_argument("--arm")
    listing.add_argument("--partition-unit")
    listing.add_argument("--party", type=int)
    listing.add_argument("--repeat", type=int)
    run = commands.add_parser("run", help="Execute one planned training run")
    run.add_argument("--manifest", type=Path, required=True)
    targets = run.add_mutually_exclusive_group(required=True)
    targets.add_argument("--run-id")
    targets.add_argument("--shard", help="Execute shard i/N of the sorted manifest IDs")
    run.add_argument("--data-root", type=Path, required=True)
    run.add_argument("--output", type=Path, required=True)
    run.add_argument("--resume", action="store_true", help="Reuse a verified attempt or start a new one")
    collection = commands.add_parser("collect", help="Verify and reconcile results from tower directories")
    collection.add_argument("--manifest", type=Path, required=True)
    collection.add_argument("--inputs", type=Path, nargs="+", required=True)
    collection.add_argument("--out", type=Path, required=True)
    report = commands.add_parser("report", help="Recompute the paired plaintext LR pilot report")
    report.add_argument("--manifest", type=Path, required=True)
    report.add_argument("--inputs", type=Path, nargs="+", required=True)
    report.add_argument("--out", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.command == "plan":
            ids = write_manifest(args.out, load_profile(args.profile))
            print(f"Planned {len(ids)} run(s) in {args.out}")
            return 0
        runs, identity = read_manifest(args.manifest)
        if args.command == "list":
            for key, spec in sorted(runs.items()):
                party = getattr(spec.trainer, "party", None)
                unit = getattr(spec.partition, "unit", None)
                filters = ((args.family, spec.trainer.family), (args.repeat, spec.repeat),
                           (args.arm, spec.trainer.arm), (args.party, party), (args.partition_unit, unit),
                           (args.dataset, spec.dataset.id))
                if all(expected is None or expected == actual for expected, actual in filters):
                    print(f"{key}\t{spec.dataset.id}\t{spec.trainer.family}\t{spec.trainer.arm}"
                          f"\trepeat={spec.repeat}\tC={spec.trainer.C}\tmax_iter={spec.trainer.max_iter}"
                          + (f"\tparty={party if party is not None else 'all'}\tunit={unit}"
                             if unit is not None else ""))
        elif args.command == "report":
            from .report import pilot_report
            print(pilot_report(runs, identity, args.manifest, args.inputs, args.out))
        elif args.command == "collect":
            from .collect import collect
            report = collect(runs, identity, args.manifest, args.inputs, args.out)
            for status in ("complete", "missing", "conflict"):
                print(f"{status}: {sum(row['status'] == status for row in report['runs'])}")
            print(f"damaged attempts: {sum(a['status'] == 'damaged' for a in report['attempts'])}")
            print(args.out / "collection.json")
        elif args.shard is not None:
            from .runner import execute
            for key in shard_ids(runs, args.shard):
                print(execute(key, runs[key], identity, args.data_root, args.output,
                              resume=args.resume, ensure_dependencies=True))
        else:
            if args.run_id not in runs:
                raise ValueError(f"Unknown run ID {args.run_id}")
            from .runner import execute
            print(execute(args.run_id, runs[args.run_id], identity, args.data_root, args.output, resume=args.resume))
        return 0
    except (OSError, ValueError, KeyError, csv.Error, PackageNotFoundError, ImportError) as exc:
        print(f"project_v: {exc}", file=sys.stderr)
        return 1
