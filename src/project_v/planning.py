import platform
from dataclasses import asdict, replace
from importlib.metadata import PackageNotFoundError, version
from pathlib import Path

from .artifacts import digest, read_json, write_json
from .config import check_keys, parse_profile
from .registry import BLOCKWISE_FAMILIES, PAIRED_ARMS, SECUREBOOST_ARMS, VERTICAL_ARMS
from .specs import PartitionSpec, RunSpec, party_trainer, uses_search


def environment():
    packages = ("joblib", "numpy", "pandas", "scikit-learn", "scipy", "threadpoolctl")
    root = Path(__file__).parent
    sources = {
        path.relative_to(root).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(root.rglob("*.py"))
    }
    installed = {package: version(package) for package in packages}
    try:
        installed["xgboost"] = version("xgboost")
    except PackageNotFoundError:
        pass
    from .trainers.secureboost import configured_runtime_identity
    fate = configured_runtime_identity()
    if fate is not None:
        installed["fate_worker"] = fate
    return {
        "python": platform.python_version(),
        "packages": installed,
        "source_sha256": digest(sources),
    }


def expand(profile):
    runs = []
    arms = (profile.trainer.arm, *profile.additional_arms)
    for seed in profile.repeats:
        base = RunSpec(profile.dataset, profile.split, profile.trainer, seed)
        if "central" in arms or set(PAIRED_ARMS).intersection(arms):
            runs.append(replace(base, trainer=replace(profile.trainer, arm="central")))
        for partition in profile.partitions:
            for arm in (*VERTICAL_ARMS, *SECUREBOOST_ARMS):
                if arm in arms and (partition.parties == 2 or base.trainer.family in BLOCKWISE_FAMILIES):
                    runs.append(replace(base, trainer=replace(profile.trainer, arm=arm), partition=partition))
            if not {"party_local", "label_holder_local"}.intersection(arms):
                continue
            searching = uses_search(profile.trainer)
            joint = "party_local" in arms and (searching or not hasattr(profile.trainer, "C"))
            if joint:
                runs.append(replace(base, trainer=replace(profile.trainer, arm="party_local"),
                                    partition=partition))
            parties = ()
            if "party_local" in arms and not joint:
                parties = range(partition.parties)
            elif "label_holder_local" in arms:
                parties = (partition.label_holder,)
            for party in parties:
                trainer = party_trainer(profile.trainer, party, partition.label_holder)
                runs.append(replace(base, trainer=trainer, partition=partition))
    return runs


def run_id(run, identity):
    return digest({"schema_version": 1, "environment": identity, "spec": asdict(run)})


def write_manifest(path, profile):
    manifest = build_manifest(profile)
    write_json(path, manifest)
    return tuple(manifest["runs"])


def build_manifest(profile):
    identity = environment()
    runs = {run_id(run, identity): asdict(run) for run in expand(profile)}
    manifest = {"schema_version": 1, "environment": identity, "runs": runs}
    if profile.excluded_partitions:
        manifest["excluded_partitions"] = list(profile.excluded_partitions)
    return manifest


def read_manifest(path):
    raw = read_json(path)
    check_keys(raw, ("schema_version", "environment", "runs"), "manifest", ("excluded_partitions",))
    if "excluded_partitions" in raw:
        from .config import string_list
        string_list(raw["excluded_partitions"], "manifest.excluded_partitions")
    if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
        raise ValueError("Unsupported manifest schema")
    identity = raw["environment"]
    check_keys(identity, ("python", "packages", "source_sha256"), "environment")
    if not isinstance(raw["runs"], dict) or not raw["runs"]:
        raise ValueError("Manifest requires at least one run")
    runs = {}
    for key, item in raw["runs"].items():
        check_keys(item, ("dataset", "split", "trainer", "repeat", "partition"), "run")
        trainer = item["trainer"]
        if not isinstance(trainer, dict):
            raise ValueError("Invalid trainer in manifest")
        profile_data = {
            "schema_version": 1, "repeats": [item["repeat"]],
            "dataset": item["dataset"], "split": item["split"], "trainer": trainer.copy(),
        }
        if item["partition"] != asdict(PartitionSpec()):
            partition = item["partition"]
            check_keys(partition, ("parties", "unit", "label_holder", "strategy", "information_distribution"),
                       "manifest partition", ("target_weights", "semantic_groups", "hybrid_weights"))
            profile_data["partition"] = {k: v for k, v in partition.items() if k != "unit"}
            profile_data["partition"]["partition_units"] = [partition["unit"]]
            profile_data["trainer"].pop("party", None)
        if key != digest({"schema_version": 1, "environment": identity, "spec": item}):
            raise ValueError(f"Invalid run digest: {key}")
        matches = [run for run in expand(parse_profile(profile_data)) if run_id(run, identity) == key]
        if len(matches) != 1:
            raise ValueError(f"Invalid partition or run digest: {key}")
        runs[key], = matches
    return runs, identity


def shard_ids(runs, shard):
    try:
        number, count = (int(part) for part in shard.split("/"))
    except ValueError as exc:
        raise ValueError("Expected shard i/N, numbered from 1 to N") from exc
    if not 1 <= number <= count:
        raise ValueError("Expected shard i/N with 1 <= i <= N")
    return sorted(runs)[number - 1::count]
