import json
import unittest
from pathlib import Path
import sys
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.models import (
    AgentStep,
    AuditResult,
    EvidenceGraph,
    EvidenceNode,
    Finding,
    RepositoryProfile,
    ScannerResult,
    SourceFile,
)
from agentaudit.report_sarif import write_sarif_report, _build_sarif


def _make_finding(
    finding_id: str = "f001",
    title: str = "Test finding",
    category: str = "SQL Injection",
    severity: str = "High",
    file_path: str = "app.py",
    line: int = 42,
    snippet: str = "cursor.execute(query)",
) -> Finding:
    return Finding(
        finding_id=finding_id,
        title=title,
        category=category,
        severity=severity,
        confidence="High",
        file_path=file_path,
        line=line,
        snippet=snippet,
        evidence="test",
        recommendation="fix it",
        scanner="rules",
    )


def _make_audit(findings: list[Finding] | None = None) -> AuditResult:
    return AuditResult(
        profile=RepositoryProfile(
            root=Path("/tmp/test"),
            languages={"Python": 1},
            dependency_files=[],
            source_files=[SourceFile(Path("/tmp/test/app.py"), "app.py", "Python", 100)],
        ),
        findings=findings or [_make_finding()],
        scanner_results=[ScannerResult("rules", "completed", "ok", [])],
        reviews=[],
        validations=[],
        evidence_graphs=[],
        evidence_ledger=[],
        agent_steps=[AgentStep("test", "test", "completed", "test")],
        mode="ci",
    )


class SarifReportTests(unittest.TestCase):
    def test_sarif_structure(self):
        audit = _make_audit()
        sarif = _build_sarif(audit)
        self.assertEqual(sarif["version"], "2.1.0")
        self.assertIn("runs", sarif)
        self.assertEqual(len(sarif["runs"]), 1)
        run = sarif["runs"][0]
        self.assertIn("tool", run)
        self.assertIn("results", run)
        self.assertEqual(run["tool"]["driver"]["name"], "agentaudit")

    def test_finding_mapped_to_result(self):
        audit = _make_audit([_make_finding(severity="Critical")])
        sarif = _build_sarif(audit)
        result = sarif["runs"][0]["results"][0]
        self.assertEqual(result["level"], "error")
        self.assertIn("locations", result)
        self.assertEqual(result["locations"][0]["physicalLocation"]["artifactLocation"]["uri"], "app.py")
        self.assertEqual(result["locations"][0]["physicalLocation"]["region"]["startLine"], 42)

    def test_severity_mapping(self):
        for severity, expected_level in [
            ("Critical", "error"),
            ("High", "error"),
            ("Medium", "warning"),
            ("Low", "note"),
            ("Info", "note"),
        ]:
            audit = _make_audit([_make_finding(severity=severity)])
            sarif = _build_sarif(audit)
            self.assertEqual(sarif["runs"][0]["results"][0]["level"], expected_level)

    def test_rules_deduplicated(self):
        findings = [_make_finding(finding_id=f"f{i}", category="SQL Injection") for i in range(5)]
        audit = _make_audit(findings)
        sarif = _build_sarif(audit)
        rules = sarif["runs"][0]["tool"]["driver"]["rules"]
        rule_ids = [r["id"] for r in rules]
        self.assertEqual(len(rule_ids), len(set(rule_ids)))

    def test_truncation_at_5000(self):
        findings = [_make_finding(finding_id=f"f{i:05d}") for i in range(6000)]
        audit = _make_audit(findings)
        sarif = _build_sarif(audit)
        self.assertEqual(len(sarif["runs"][0]["results"]), 5000)

    def test_write_sarif_file(self):
        audit = _make_audit()
        with tempfile.TemporaryDirectory() as tmpdir:
            out = Path(tmpdir) / "report.sarif"
            result_path = write_sarif_report(audit, out)
            self.assertTrue(result_path.exists())
            data = json.loads(result_path.read_text(encoding="utf-8"))
            self.assertEqual(data["version"], "2.1.0")

    def test_snippet_included(self):
        audit = _make_audit([_make_finding(snippet="eval(user_input)")])
        sarif = _build_sarif(audit)
        result = sarif["runs"][0]["results"][0]
        self.assertIn("snippet", result["locations"][0]["physicalLocation"]["region"])


if __name__ == "__main__":
    unittest.main()
