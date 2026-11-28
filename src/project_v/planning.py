import platform
from dataclasses import asdict
from importlib.metadata import version
from pathlib import Path

from .artifacts import digest, read_json, write_json
from .config import check_keys, parse_profile
from .specs import RunSpec


def environment():
    packages = ("joblib", "numpy", "pandas", "scikit-learn", "scipy", "threadpoolctl")
    root = Path(__file__).parent
    sources = {
        path.relative_to(root).as_posix(): path.read_text(encoding="utf-8")
        for path in sorted(root.rglob("*.py"))
    }
    return {
        "python": platform.python_version(),
        "packages": {package: version(package) for package in packages},
        "source_sha256": digest(sources),
    }


def expand(profile):
    return [RunSpec(profile.dataset, profile.split, profile.trainer, seed) for seed in profile.repeats]


def run_id(run, identity):
    return digest({"schema_version": 1, "environment": identity, "spec": asdict(run)})


def write_manifest(path, profile):
    identity = environment()
    runs = {run_id(run, identity): asdict(run) for run in expand(profile)}
    write_json(path, {"schema_version": 1, "environment": identity, "runs": runs})
    return tuple(runs)


def read_manifest(path):
    raw = read_json(path)
    check_keys(raw, ("schema_version", "environment", "runs"), "manifest")
    if type(raw["schema_version"]) is not int or raw["schema_version"] != 1:
        raise ValueError("Unsupported manifest schema")
    identity = raw["environment"]
    check_keys(identity, ("python", "packages", "source_sha256"), "environment")
    if not isinstance(raw["runs"], dict) or not raw["runs"]:
        raise ValueError("Manifest requires at least one run")
    runs = {}
    for key, item in raw["runs"].items():
        check_keys(item, ("dataset", "split", "trainer", "repeat", "partition"), "run")
        profile = parse_profile({
            "schema_version": 1, "repeats": [item["repeat"]],
            **{k: item[k] for k in ("dataset", "split", "trainer")},
        })
        run, = expand(profile)
        if item["partition"] != asdict(run.partition) or key != run_id(run, identity):
            raise ValueError(f"Invalid partition or run digest: {key}")
        runs[key] = run
    return runs, identity
