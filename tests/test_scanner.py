from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.repository import analyze_repository
from agentaudit.scanners.rules import RuleBasedScanner
from agentaudit.filtering import dedup_findings
from agentaudit.models import Finding


class RuleScannerTests(unittest.TestCase):
    def test_scanner_detects_secret_and_command_injection(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "\n".join(
                    [
                        "import sqlite3",
                        "import os",
                        "API_KEY = 'demo_secret_token_12345'",
                        "def search(cursor, name):",
                        "    return cursor.execute(f\"select * from users where name = '{name}'\")",
                        "def ping(host):",
                        "    return os.system('ping ' + host)",
                    ]
                ),
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            result = RuleBasedScanner().scan(profile)
            findings = result.findings
            categories = {finding.category for finding in findings}

            self.assertEqual(result.status, "completed")
            self.assertIn("Secret Exposure", categories)
            self.assertIn("Command Injection", categories)
            self.assertIn("SQL Injection", categories)

    def test_multi_tool_findings_at_same_sink_are_fused(self) -> None:
        first = Finding(
            finding_id="rules-1", title="Command pattern", category="Command Injection",
            severity="High", confidence="Medium", file_path="app.py", line=10,
            snippet="os.system(value)", evidence="rule evidence", recommendation="fix", scanner="rules",
        )
        second = Finding(
            finding_id="codeql-1", title="CWE-78", category="CWE-78",
            severity="High", confidence="High", file_path="app.py", line=10,
            snippet="os.system(value)", evidence="CodeQL flow", recommendation="fix", scanner="codeql",
        )

        merged = dedup_findings([first, second])

        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0].scanner, "multi-scanner")
        self.assertEqual(merged[0].confidence, "High")
        self.assertEqual(merged[0].metadata["scanner_sources"], ["codeql", "rules"])

    def test_adjacent_cross_tool_findings_are_fused(self) -> None:
        first = Finding(
            finding_id="rules-1", title="SQL pattern", category="SQL Injection",
            severity="High", confidence="Medium", file_path="app.py", line=10,
            snippet="query = build(value)", evidence="rule", recommendation="fix", scanner="rules",
        )
        second = Finding(
            finding_id="codeql-1", title="CWE-89", category="CWE-89: SQL Injection",
            severity="High", confidence="High", file_path="app.py", line=12,
            snippet="cursor.execute(query)", evidence="flow", recommendation="fix", scanner="codeql",
        )

        merged = dedup_findings([first, second])

        self.assertEqual(len(merged), 1)
        self.assertEqual(merged[0].metadata["scanner_sources"], ["codeql", "rules"])

    def test_runner_writes_machine_readable_scanner_artifact(self) -> None:
        from agentaudit.scanners.runner import run_scanners
        import json

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "target"
            output = Path(temp_dir) / "report"
            root.mkdir()
            (root / "app.py").write_text("TOKEN = 'demo_secret_token_12345'\n", encoding="utf-8")

            findings, results, _stats, _quality = run_scanners(analyze_repository(root), ["rules"], artifact_dir=output)

            self.assertEqual(len(findings), 1)
            self.assertEqual(len(results[0].artifacts), 1)
            artifact = Path(results[0].artifacts[0])
            self.assertTrue(artifact.exists())
            self.assertEqual(json.loads(artifact.read_text(encoding="utf-8"))["name"], "rule-based-scanner")


if __name__ == "__main__":
    unittest.main()
