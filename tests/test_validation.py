from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.repository import analyze_repository
from agentaudit.scanners.rules import RuleBasedScanner
from agentaudit.validation.safe import SafeValidationGenerator
from agentaudit.models import Finding
from agentaudit.runtime import _candidate_probe_targets_for_finding


class SafeValidationTests(unittest.TestCase):
    def test_validation_generator_creates_artifacts_for_findings(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "project"
            output = Path(temp_dir) / "reports"
            root.mkdir()
            (root / "app.py").write_text(
                "\n".join(
                    [
                        "import os",
                        "API_KEY = 'demo_secret_token_12345'",
                        "def ping(host):",
                        "    return os.system('ping ' + host)",
                    ]
                ),
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            findings = RuleBasedScanner().scan(profile).findings
            validations = SafeValidationGenerator().generate(profile, findings, output)

            self.assertEqual(len(validations), 2)
            self.assertTrue(all(validation.artifacts for validation in validations))
            for validation in validations:
                for artifact in validation.artifacts:
                    self.assertTrue(Path(artifact).exists())

    def test_command_validation_artifact_does_not_execute_command(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "project"
            output = Path(temp_dir) / "reports"
            root.mkdir()
            (root / "app.py").write_text(
                "import os\ndef ping(host):\n    return os.system('ping ' + host)\n",
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            finding = RuleBasedScanner().scan(profile).findings[0]
            validation = SafeValidationGenerator().generate(profile, [finding], output)[0]
            artifact_text = Path(validation.artifacts[0]).read_text(encoding="utf-8")

            self.assertEqual(validation.safety_level, "dry_run_no_execution")
            self.assertIn("No command was executed", artifact_text)
            self.assertTrue(any(artifact.endswith(".Dockerfile") for artifact in validation.artifacts))
            self.assertTrue(any(artifact.endswith("_run_docker.ps1") for artifact in validation.artifacts))

    def test_runtime_probe_uses_options_for_mutating_routes(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("print('test')\n", encoding="utf-8")
            profile = analyze_repository(root)
            profile = profile.__class__(
                root=profile.root,
                languages=profile.languages,
                dependency_files=profile.dependency_files,
                source_files=profile.source_files,
                frameworks=profile.frameworks,
                entry_points=[
                    {"type": "FastAPI route", "file": "app.py", "line": 4, "signature": "@app.post('/admin/run')"},
                    {"type": "FastAPI route", "file": "app.py", "line": 8, "signature": "@app.get('/search')"},
                ],
                symbols=profile.symbols,
                data_flows=profile.data_flows,
                runtime=profile.runtime,
            )
            finding = Finding(
                finding_id="f1", title="Command candidate", category="Command Injection",
                severity="High", confidence="Medium", file_path="app.py", line=4,
                snippet="exec(value)", evidence="test", recommendation="fix", scanner="test",
            )

            targets = _candidate_probe_targets_for_finding(profile, finding)

            self.assertIn(("OPTIONS", "/admin/run"), targets)
            self.assertIn(("GET", "/search"), targets)


if __name__ == "__main__":
    unittest.main()
