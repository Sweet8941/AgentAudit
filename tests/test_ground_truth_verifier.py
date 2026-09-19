from __future__ import annotations

import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path


def _module():
    script = Path(__file__).resolve().parents[1] / "experiments" / "verify_ground_truth.py"
    spec = importlib.util.spec_from_file_location("verify_ground_truth", script)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


class GroundTruthVerifierTests(unittest.TestCase):
    def test_snapshot_and_placeholder_commit_are_rejected(self) -> None:
        module = _module()
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            snapshot = root / "snapshot"
            snapshot.mkdir()
            dataset = root / "ground-truth.json"
            dataset.write_text(json.dumps({
                "dataset_status": "verified",
                "vulnerabilities": [{
                    "id": "CVE-test",
                    "repository_url": "https://example.invalid/repo",
                    "vulnerable_tag": "v1.0.0",
                    "fix_commit": "a1b2c3d4e5f6a7b8c9d0e1f2a3b4c5d6e7f8a9b0",
                    "affected_files": ["app.py"],
                    "advisory_url": "https://example.invalid/advisory",
                    "local_path": str(snapshot),
                }],
            }), encoding="utf-8")

            report = module.verify_dataset(dataset)

            self.assertFalse(report["verified"])
            problems = report["entries"][0]["problems"]
            self.assertTrue(any("placeholder" in item for item in problems))
            self.assertTrue(any("without .git" in item for item in problems))


if __name__ == "__main__":
    unittest.main()
