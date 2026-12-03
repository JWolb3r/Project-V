import argparse
import csv
import sys
from importlib.metadata import PackageNotFoundError
from pathlib import Path

from .artifacts import digest, write_json
from .catalog import describe_catalog, select_profile
from .config import load_profile
from .planning import build_manifest, read_manifest, shard_ids, write_manifest


def parse_pca_components(value):
    try:
        return int(value)
    except ValueError:
        return float(value)


def main(argv=None):
    parser = argparse.ArgumentParser(prog="project_v", description="Project V experiment runner")
    commands = parser.add_subparsers(dest="command", required=True)
    catalog = commands.add_parser("catalog", help="Show selectable datasets, training arms and partitions")
    catalog.add_argument("--profiles", type=Path, default=Path("profiles"))
    train = commands.add_parser("train", help="Select an experiment and execute its manifest")
    source = train.add_mutually_exclusive_group(required=True)
    source.add_argument("--dataset", help="Dataset ID from the catalog")
    source.add_argument("--profile", type=Path, help="Saved experiment profile")
    train.add_argument("--profiles", type=Path, default=Path("profiles"))
    train.add_argument("--data-root", type=Path, help="Catalog data directory or CSV directory for --profile")
    train.add_argument("--output", type=Path, default=Path("outputs"))
    train.add_argument("--family")
    train.add_argument("--arm", action="append", help="Repeat to select several training arms")
    train.add_argument("--seed", action="append", type=int)
    train.add_argument("--C", dest="regularization", nargs="+", type=float)
    train.add_argument("--max-iter", type=int)
    train.add_argument("--search", action="store_true", help="Use the model family's default candidate list")
    train.add_argument("--n-estimators", type=int)
    train.add_argument("--max-depth", type=int)
    train.add_argument("--learning-rate", type=float)
    train.add_argument("--hidden-width", type=int)
    train.add_argument("--alpha", type=float)
    train.add_argument("--var-smoothing", type=float)
    train.add_argument("--n-neighbors", type=int)
    train.add_argument("--distance-p", type=int)
    train.add_argument("--parties", type=int)
    train.add_argument("--label-holder", type=int)
    train.add_argument("--strategy")
    train.add_argument("--information-distribution")
    train.add_argument("--target-weights", type=float, nargs="+")
    train.add_argument("--partition-unit", action="append")
    train.add_argument("--numeric-imputation", choices=("mean", "median", "constant"))
    train.add_argument("--categorical-imputation", choices=("most_frequent", "constant"))
    train.add_argument("--scaling", choices=("standard", "minmax", "robust", "none"))
    train.add_argument("--encoding", choices=("onehot", "ordinal"),
                       help="Ordinal encoding requires category order in the dataset contract")
    train.add_argument("--outlier-method", choices=("none", "iqr"), help="Default numeric outlier treatment")
    train.add_argument("--outlier-iqr-factor", type=float, help="Clip numeric outliers using fitted IQR fences")
    train.add_argument("--feature-selection-k", type=int, help="Select k prepared features by ANOVA F-score")
    train.add_argument("--pca-components", type=parse_pca_components, help="Component count or variance fraction, e.g. 0.95")
    train.add_argument("--class-imbalance", choices=("none", "random_over", "random_under"))
    train.add_argument("--dry-run", action="store_true", help="Show resolved runs without writing or fitting")
    train.add_argument("--resume", action="store_true", help="Reuse verified attempts")
    plan = commands.add_parser("plan", help="Freeze an experiment profile into a manifest")
    plan.add_argument("--profile", type=Path, required=True)
    plan.add_argument("--out", type=Path, required=True)
    listing = commands.add_parser("list", help="List matching runs from a frozen manifest")
    listing.add_argument("--manifest", type=Path, required=True)
    listing.add_argument("--dataset")
    listing.add_argument("--family")
    listing.add_argument("--arm")
    listing.add_argument("--partition-unit")
    listing.add_argument("--strategy")
    listing.add_argument("--parties", type=int)
    listing.add_argument("--information-distribution")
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
    benchmark = commands.add_parser("benchmark-report", help="Compare verified results across training arms")
    benchmark.add_argument("--manifest", type=Path, required=True)
    benchmark.add_argument("--inputs", type=Path, nargs="+", required=True)
    benchmark.add_argument("--out", type=Path, required=True)
    benchmark.add_argument("--data-root", type=Path, help="Directory with the manifest dataset for fusion replay")
    args = parser.parse_args(argv)
    try:
        if args.command == "catalog":
            print(describe_catalog(args.profiles))
            return 0
        if args.command == "train":
            return run_selected(args)
        if args.command == "plan":
            profile = load_profile(args.profile)
            ids = write_manifest(args.out, profile)
            print(f"Planned {len(ids)} run(s) in {args.out}")
            if profile.excluded_partitions:
                print(f"Partition exclusions recorded in manifest: {len(profile.excluded_partitions)}")
            return 0
        runs, identity = read_manifest(args.manifest)
        if args.command == "list":
            for key, spec in sorted(runs.items()):
                party = getattr(spec.trainer, "party", None)
                unit = getattr(spec.partition, "unit", None)
                filters = ((args.family, spec.trainer.family), (args.repeat, spec.repeat),
                           (args.arm, spec.trainer.arm), (args.party, party), (args.partition_unit, unit),
                           (args.dataset, spec.dataset.id), (args.strategy, spec.partition.strategy),
                           (args.parties, spec.partition.parties),
                           (args.information_distribution, getattr(spec.partition, "information_distribution", None)))
                if all(expected is None or expected == actual for expected, actual in filters):
                    print(f"{key}\t{spec.dataset.id}\t{spec.trainer.family}\t{spec.trainer.arm}"
                          f"\trepeat={spec.repeat}\t{parameter_summary(vars(spec.trainer))}"
                          + (f"\tparty={party if party is not None else 'all'}\tunit={unit}"
                             f"\tstrategy={spec.partition.strategy}\tparties={spec.partition.parties}"
                             f"\tinformation={spec.partition.information_distribution}"
                             if unit is not None else ""))
        elif args.command == "report":
            from .report import pilot_report
            print(pilot_report(runs, identity, args.manifest, args.inputs, args.out))
        elif args.command == "benchmark-report":
            from .benchmark_report import benchmark_report
            print(benchmark_report(runs, identity, args.manifest, args.inputs, args.out, args.data_root))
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


def run_selected(args):
    if args.profile is not None:
        if args.search or any(value is not None for value in (args.family, args.arm, args.seed, args.regularization,
                                               args.max_iter, args.parties, args.label_holder, args.strategy,
                                               args.information_distribution, args.partition_unit, args.target_weights,
                                               args.numeric_imputation, args.categorical_imputation,
                                               args.scaling, args.encoding, args.outlier_iqr_factor, args.outlier_method,
                                               args.feature_selection_k, args.pca_components, args.class_imbalance,
                                               args.n_estimators, args.max_depth,
                                               args.learning_rate, args.hidden_width, args.alpha,
                                               args.var_smoothing, args.n_neighbors, args.distance_p)):
            raise ValueError("Set experiment options in the saved profile when using --profile")
        profile = load_profile(args.profile)
        data_root = args.data_root if args.data_root is not None else args.profile.parent
    else:
        args.family = args.family or "logistic"
        args.data_root = args.data_root if args.data_root is not None else Path("Data")
        profile, data_root = select_profile(args)

    dataset_path = data_root / profile.dataset.filename
    if not dataset_path.is_file():
        raise ValueError(f"Dataset file not found: {dataset_path}")
    manifest = build_manifest(profile)
    path = args.output / "manifests" / f"{digest(manifest)}.json"
    print(f"Dataset {profile.dataset.id}: {dataset_path}")
    preprocessing = getattr(profile.dataset, "preprocessing", None)
    if preprocessing is None:
        print("Preprocessing: standard scaling fitted on training data")
    else:
        print(f"Preprocessing: {preprocessing}")
    print(f"Split: {profile.split.strategy}, selection={profile.split.selection_fraction:g}, "
          f"test={profile.split.test_fraction:g}, folds={profile.split.inner_folds}")
    for key, run in manifest["runs"].items():
        trainer, partition = run["trainer"], run["partition"]
        condition = f"{partition['strategy']}, parties={partition['parties']}"
        if "unit" in partition:
            condition += (f", unit={partition['unit']}, label_holder={partition['label_holder']}, "
                          f"information={partition['information_distribution']}")
        print(f"{key}\tseed={run['repeat']}\t{trainer['family']}/{trainer['arm']}"
              f"\t{parameter_summary(trainer)}\t{condition}")
    if args.dry_run:
        for reason in profile.excluded_partitions:
            print(f"Excluded: {reason}")
        return 0
    from .registry import SECUREBOOST_ARMS
    arms = {run["trainer"]["arm"] for run in manifest["runs"].values()}
    if arms.intersection(SECUREBOOST_ARMS):
        from .trainers.secureboost import require_runtime
        require_runtime()
    if (profile.trainer.family == "xgboost" and arms.difference(SECUREBOOST_ARMS)
            and "xgboost" not in manifest["environment"]["packages"]):
        raise ValueError("XGBoost requires the optional project-v[xgboost] dependency")

    from .runner import execute
    write_json(path, manifest)
    print(f"Manifest: {path}")
    runs, identity = read_manifest(path)
    for key in manifest["runs"]:
        print(execute(key, runs[key], identity, data_root, args.output,
                      resume=args.resume, ensure_dependencies=True))
    return 0


def parameter_summary(trainer):
    if "parameters" in trainer:
        if "candidates" in trainer:
            return f"candidates={list(trainer['candidates'])}"
        return ", ".join(f"{key}={value}" for key, value in trainer["parameters"].items())
    return f"C={trainer['C']}\tmax_iter={trainer['max_iter']}"
