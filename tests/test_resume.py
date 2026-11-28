import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from project_v.artifacts import file_hash, read_json, write_json
from project_v.config import load_profile
from project_v.planning import read_manifest, write_manifest
from project_v.runner import execute
from project_v.trainers.sklearn import load_model


DATA = Path(__file__).resolve().parents[1] / "examples" / "development"


class Resume(unittest.TestCase):
    def test_process_exit_during_write_and_cli_recovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            manifest = output / "manifest.json"
            key, = write_manifest(manifest, load_profile(DATA / "profile.toml"))
            args = ["run", "--manifest", str(manifest), "--run-id", key, "--output", tmp,
                    "--data-root", str(DATA), "--resume"]
            stop_while_writing = """
import os
import sys
from project_v.cli import main
from project_v.trainers import sklearn

def interrupt(model, classes, path):
    path.write_bytes(b'partial')
    os._exit(71)

sklearn.save_model = interrupt
sys.exit(main(sys.argv[1:]))
"""
            stopped = subprocess.run([sys.executable, "-c", stop_while_writing, *args], capture_output=True)
            self.assertEqual(stopped.returncode, 71, stopped.stderr)
            root = output / "runs" / key
            partial, = root.iterdir()
            self.assertFalse((partial / "complete.json").exists())

            def resume():
                result = subprocess.run([sys.executable, "-m", "project_v", *args],
                                        capture_output=True, text=True, check=True)
                return Path(result.stdout.strip())

            recovered = resume()
            self.assertNotEqual(partial, recovered)
            self.assertEqual((partial / "model.joblib").read_bytes(), b"partial")
            self.assertEqual(read_json(partial / "split.json"), read_json(recovered / "split.json"))
            load_model(recovered / "model.joblib")
            marker = recovered / "complete.json"
            for name, checksum in read_json(marker)["sha256"].items():
                self.assertEqual(file_hash(recovered / name), checksum)
            self.assertEqual(resume(), recovered)
            self.assertEqual(len(list(root.iterdir())), 2)

            # A marker cannot define its own shorter list of mandatory files.
            record = read_json(marker)
            del record["sha256"]["model.joblib"]
            write_json(marker, record)
            self.assertNotEqual(resume(), recovered)

    def test_resume_recreates_damaged_central_dependency(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp)
            manifest = output / "manifest.json"
            write_manifest(manifest, load_profile(DATA / "vertical-search.toml"))
            runs, identity = read_manifest(manifest)
            key, run = next((k, r) for k, r in runs.items() if r.trainer.arm == "vertical_transfer")
            def resume():
                return execute(key, run, identity, DATA, output, resume=True)
            first = resume()
            source = read_json(first / "pairing.json")
            central = output / "runs" / source["central_run_id"] / source["central_attempt_id"]
            (central / "winner.json").write_bytes(b"damaged")
            second = resume()
            self.assertNotEqual(first, second)
            self.assertNotEqual(read_json(second / "pairing.json")["central_attempt_id"], central.name)
            self.assertEqual(resume(), second)
            self.assertEqual((central / "winner.json").read_bytes(), b"damaged")
