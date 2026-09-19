from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.batch import load_targets, run_batch


class BatchTests(unittest.TestCase):
    def test_load_targets_accepts_manifest_object(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            manifest = Path(temp_dir) / "targets.json"
            manifest.write_text(
                json.dumps(
                    {
                        "targets": [
                            {
                                "name": "sample",
                                "url": "https://example.invalid/sample",
                                "local_path": "sample",
                            }
                        ]
                    }
                ),
                encoding="utf-8",
            )

            targets = load_targets(manifest)

            self.assertEqual(len(targets), 1)
            self.assertEqual(targets[0].name, "sample")

    def test_run_batch_scans_existing_target_and_skips_missing_target(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            base = Path(temp_dir)
            project = base / "sample-project"
            project.mkdir()
            (project / "app.py").write_text(
                "TOKEN = 'demo_secret_token_12345'\n",
                encoding="utf-8",
            )
            manifest = base / "targets.json"
            manifest.write_text(
                json.dumps(
                    {
                        "targets": [
                            {"name": "sample project", "local_path": "sample-project"},
                            {"name": "missing project", "local_path": "missing-project"},
                        ]
                    }
                ),
                encoding="utf-8",
            )
            output_dir = base / "batch-reports"

            result = run_batch(
                manifest_path=manifest,
                output_dir=output_dir,
                scanner_names=["rules"],
                review=True,
                validate=True,
            )

            self.assertEqual(result.total_targets, 2)
            self.assertEqual(result.scanned_targets, 1)
            self.assertEqual(result.skipped_targets, 0)
            self.assertEqual(result.failed_targets, 1)
            self.assertEqual(result.total_findings, 1)
            self.assertTrue((output_dir / "batch-report.json").exists())
            self.assertTrue((output_dir / "batch-report.md").exists())
            self.assertTrue((output_dir / "batch-report.html").exists())
            markdown = (output_dir / "batch-report.md").read_text(encoding="utf-8")
            self.assertIn("批量评测报告", markdown)
            self.assertIn("严重等级分布", markdown)
            self.assertEqual(result.severity_counts["High"], 1)
            target = result.target_results[0]
            self.assertGreater(target.evidence_graphs, 0)
            self.assertGreater(len(target.agent_steps), 0)
            report_data = json.loads(Path(target.json_report).read_text(encoding="utf-8"))
            self.assertGreater(len(report_data["agent_steps"]), 0)
            self.assertIn("iterations", report_data)
            self.assertIn("search_results", report_data)
            batch_data = json.loads((output_dir / "batch-report.json").read_text(encoding="utf-8"))
            self.assertIn("evidence_graphs", batch_data["target_results"][0])
            self.assertIn("llm_calls", batch_data["target_results"][0])


if __name__ == "__main__":
    unittest.main()
