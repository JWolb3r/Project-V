import argparse
import csv
import sys
from importlib.metadata import PackageNotFoundError
from pathlib import Path

from .config import load_profile
from .planning import read_manifest, write_manifest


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
    run.add_argument("--run-id", required=True)
    run.add_argument("--data-root", type=Path, required=True)
    run.add_argument("--output", type=Path, required=True)
    run.add_argument("--resume", action="store_true", help="Reuse a verified attempt or start a new one")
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
        else:
            if args.run_id not in runs:
                raise ValueError(f"Unknown run ID {args.run_id}")
            from .runner import execute
            print(execute(args.run_id, runs[args.run_id], identity, args.data_root, args.output, resume=args.resume))
        return 0
    except (OSError, ValueError, KeyError, csv.Error, PackageNotFoundError, ImportError) as exc:
        print(f"project_v: {exc}", file=sys.stderr)
        return 1
