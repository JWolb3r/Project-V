import hashlib
import json
import os
import shutil
import tempfile
from pathlib import Path


def digest(value):
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def file_hash(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", dir=path.parent, delete=False) as stream:
            tmp = Path(stream.name)
            json.dump(value, stream, ensure_ascii=False, indent=2, sort_keys=True, allow_nan=False)
            stream.write("\n")
        os.replace(tmp, path)
    finally:
        if tmp is not None:
            tmp.unlink(missing_ok=True)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def cached_local_model(store, fit_id, destination):
    directory = store / "fits"
    reference = directory / f"{fit_id}.json"
    if not reference.exists():
        return False
    record = read_json(reference)
    checksum = record["sha256"]
    if (record["fit_id"] != fit_id or not isinstance(checksum, str) or len(checksum) != 64
            or any(char not in "0123456789abcdef" for char in checksum)):
        raise ValueError("Invalid local fit reference")
    shutil.copyfile(directory / "objects" / f"{checksum}.joblib", destination)
    if file_hash(destination) != checksum:
        raise ValueError("Cached local model digest mismatch")
    return True


def publish_local_model(store, fit_id, source):
    directory = store / "fits"
    objects = directory / "objects"
    objects.mkdir(parents=True, exist_ok=True)
    checksum = file_hash(source)
    # Concurrent writers can publish complete blobs without replacing another fit's bytes.
    with tempfile.NamedTemporaryFile(dir=objects, delete=False) as stream:
        temp = Path(stream.name)
    try:
        shutil.copyfile(source, temp)
        os.replace(temp, objects / f"{checksum}.joblib")
        write_json(directory / f"{fit_id}.json", {"fit_id": fit_id, "sha256": checksum})
    finally:
        temp.unlink(missing_ok=True)
