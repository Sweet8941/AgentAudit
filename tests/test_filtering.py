from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.filtering import (
    EXCLUDED_DIR_PATTERNS,
    is_excluded_path,
    dedup_key,
    filter_findings,
    dedup_findings,
    separate_quality_vs_security,
    _finding_family,
)
from agentaudit.models import Finding


def _f(
    finding_id: str = "f1",
    title: str = "Test",
    category: str = "Command Injection",
    severity: str = "High",
    confidence: str = "Medium",
    file_path: str = "app.py",
    line: int = 10,
    scanner: str = "rules",
    metadata: dict | None = None,
) -> Finding:
    return Finding(
        finding_id=finding_id,
        title=title,
        category=category,
        severity=severity,
        confidence=confidence,
        file_path=file_path,
        line=line,
        snippet="code",
        evidence="evidence",
        recommendation="fix",
        scanner=scanner,
        metadata=metadata or {},
    )


class ExcludedPathTests(unittest.TestCase):
    def test_test_dirs_excluded(self) -> None:
        self.assertTrue(is_excluded_path("tests/test_app.py"))
        self.assertTrue(is_excluded_path("src/test/main.py"))
        self.assertTrue(is_excluded_path("project/testing/conftest.py"))
        self.assertTrue(is_excluded_path("SAMPLES/sample-keys/client.key"))
        self.assertTrue(is_excluded_path("internal/testdata/config.go"))
        self.assertTrue(is_excluded_path("internal/dbtest/dbtest.go"))

    def test_vendor_and_node_modules_excluded(self) -> None:
        self.assertTrue(is_excluded_path("vendor/lib.py"))
        self.assertTrue(is_excluded_path("node_modules/foo/bar.js"))
        self.assertTrue(is_excluded_path("third_party/x.py"))

    def test_docs_and_examples_excluded(self) -> None:
        self.assertTrue(is_excluded_path("docs/conf.py"))
        self.assertTrue(is_excluded_path("examples/demo.py"))
        self.assertTrue(is_excluded_path("demo/app.py"))

    def test_build_and_dist_excluded(self) -> None:
        self.assertTrue(is_excluded_path("build/output.o"))
        self.assertTrue(is_excluded_path("dist/package.whl"))

    def test_venv_excluded(self) -> None:
        self.assertTrue(is_excluded_path(".venv/lib/site.py"))
        self.assertTrue(is_excluded_path("venv/lib/site.py"))

    def test_migrations_excluded(self) -> None:
        self.assertTrue(is_excluded_path("migrations/0001_initial.py"))
        self.assertTrue(is_excluded_path("alembic/versions/abc.py"))

    def test_normal_path_not_excluded(self) -> None:
        self.assertFalse(is_excluded_path("src/app.py"))
        self.assertFalse(is_excluded_path("myproject/views.py"))

    def test_test_file_suffixes_excluded(self) -> None:
        self.assertTrue(is_excluded_path("app_test.py"))
        self.assertTrue(is_excluded_path("app_tests.py"))
        self.assertTrue(is_excluded_path("app.test.js"))

    def test_windows_path_separators(self) -> None:
        self.assertTrue(is_excluded_path("tests\\test_app.py"))
        self.assertTrue(is_excluded_path("vendor\\lib.py"))


class FilterFindingsTests(unittest.TestCase):
    def test_excludes_test_findings_by_default(self) -> None:
        findings = [
            _f(file_path="app.py"),
            _f(finding_id="f2", file_path="tests/test_app.py"),
            _f(finding_id="f3", file_path="docs/conf.py"),
        ]
        filtered = filter_findings(findings)
        self.assertEqual(len(filtered), 1)
        self.assertEqual(filtered[0].file_path, "app.py")

    def test_include_tests_keeps_all(self) -> None:
        findings = [
            _f(file_path="app.py"),
            _f(finding_id="f2", file_path="tests/test_app.py"),
        ]
        filtered = filter_findings(findings, include_tests=True)
        self.assertEqual(len(filtered), 2)

    def test_empty_list_returns_empty(self) -> None:
        self.assertEqual(filter_findings([]), [])


class DedupKeyTests(unittest.TestCase):
    def test_same_category_file_line_same_key(self) -> None:
        f1 = _f(category="Command Injection", file_path="app.py", line=10)
        f2 = _f(finding_id="f2", category="Command Injection", file_path="app.py", line=10, scanner="codeql")
        self.assertEqual(dedup_key(f1), dedup_key(f2))

    def test_different_line_different_key(self) -> None:
        f1 = _f(line=10)
        f2 = _f(finding_id="f2", line=20)
        self.assertNotEqual(dedup_key(f1), dedup_key(f2))

    def test_cwe_category_normalized_to_family(self) -> None:
        f1 = _f(category="CWE-78")
        f2 = _f(finding_id="f2", category="Command Injection")
        self.assertEqual(dedup_key(f1), dedup_key(f2))

    def test_code_flow_sink_in_key(self) -> None:
        f1 = _f(metadata={"code_flow": [{"path": "sink.py", "line": 42}]})
        f2 = _f(finding_id="f2", metadata={})
        self.assertNotEqual(dedup_key(f1), dedup_key(f2))

    def test_windows_path_normalized(self) -> None:
        f1 = _f(file_path="src\\app.py")
        f2 = _f(finding_id="f2", file_path="src/app.py")
        self.assertEqual(dedup_key(f1), dedup_key(f2))


class DedupFindingsTests(unittest.TestCase):
    def test_deduplicates_same_key_findings(self) -> None:
        f1 = _f(severity="High", confidence="Medium", scanner="rules")
        f2 = _f(finding_id="f2", severity="High", confidence="High", scanner="codeql")
        result = dedup_findings([f1, f2])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].confidence, "High")
        self.assertEqual(result[0].scanner, "multi-scanner")

    def test_keeps_different_key_findings(self) -> None:
        f1 = _f(file_path="a.py", line=10)
        f2 = _f(finding_id="f2", file_path="b.py", line=20)
        result = dedup_findings([f1, f2])
        self.assertEqual(len(result), 2)

    def test_highest_severity_kept(self) -> None:
        f1 = _f(severity="Low", scanner="rules")
        f2 = _f(finding_id="f2", severity="Critical", scanner="codeql")
        result = dedup_findings([f1, f2])
        self.assertEqual(result[0].severity, "Critical")

    def test_merged_scanner_sources(self) -> None:
        f1 = _f(scanner="rules")
        f2 = _f(finding_id="f2", scanner="codeql")
        f3 = _f(finding_id="f3", scanner="semgrep")
        result = dedup_findings([f1, f2, f3])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].metadata["scanner_sources"], ["codeql", "rules", "semgrep"])

    def test_single_finding_unchanged(self) -> None:
        f1 = _f()
        result = dedup_findings([f1])
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0].scanner, "rules")


class FindingFamilyTests(unittest.TestCase):
    def test_cwe_mapping(self) -> None:
        self.assertEqual(_finding_family("CWE-78"), "command-injection")
        self.assertEqual(_finding_family("CWE-89"), "sql-injection")
        self.assertEqual(_finding_family("CWE-79"), "xss")

    def test_keyword_fallback(self) -> None:
        self.assertEqual(_finding_family("SQL Injection"), "sql-injection")
        self.assertEqual(_finding_family("Path Traversal"), "path-traversal")
        self.assertEqual(_finding_family("Hardcoded Secret"), "secret-exposure")

    def test_unknown_returns_normalized(self) -> None:
        self.assertEqual(_finding_family("Custom Issue"), "custom issue")


class SeparateQualityVsSecurityTests(unittest.TestCase):
    def test_command_injection_is_security(self) -> None:
        f1 = _f(category="Command Injection")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 1)
        self.assertEqual(len(quality), 0)

    def test_sql_injection_is_security(self) -> None:
        f1 = _f(category="SQL Injection")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 1)
        self.assertEqual(len(quality), 0)

    def test_cwe_category_is_security(self) -> None:
        f1 = _f(category="CWE-78")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 1)
        self.assertEqual(len(quality), 0)

    def test_bandit_quality_prefix_is_quality(self) -> None:
        f1 = _f(title="B001: Do not use bare except")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 0)
        self.assertEqual(len(quality), 1)

    def test_quality_keyword_is_quality(self) -> None:
        f1 = _f(title="Unused import detected", category="Code Style")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 0)
        self.assertEqual(len(quality), 1)

    def test_low_severity_low_confidence_is_quality(self) -> None:
        f1 = _f(severity="Low", confidence="Low", category="Generic Issue")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(quality), 1)

    def test_mixed_findings_separated(self) -> None:
        findings = [
            _f(category="Command Injection"),
            _f(finding_id="f2", title="B001: bare except", category="Style"),
            _f(finding_id="f3", category="SQL Injection"),
            _f(finding_id="f4", title="Complexity too high", category="Maintainability"),
        ]
        security, quality = separate_quality_vs_security(findings)
        self.assertEqual(len(security), 2)
        self.assertEqual(len(quality), 2)

    def test_secret_exposure_is_security(self) -> None:
        f1 = _f(category="Secret Exposure")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 1)

    def test_xss_is_security(self) -> None:
        f1 = _f(category="XSS")
        security, quality = separate_quality_vs_security([f1])
        self.assertEqual(len(security), 1)


if __name__ == "__main__":
    unittest.main()
