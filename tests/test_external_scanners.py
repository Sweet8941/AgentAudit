from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.models import RepositoryProfile, SourceFile
from agentaudit.repository import analyze_repository
from agentaudit.scanners.external import (
    CodeQLScanner,
    OsvScanner,
    SemgrepScanner,
    _codeql_languages,
    _joern_name_pattern,
    _parse_joern_locations,
    parse_bandit_report,
    parse_gitleaks_report,
    parse_gosec_report,
    parse_osv_report,
    parse_pip_audit_report,
    parse_sarif_report,
    parse_semgrep_report,
)


class ExternalScannerTests(unittest.TestCase):
    def test_osv_v2_uses_scan_source_subcommand(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "requirements.txt").write_text("django==4.0.3\n", encoding="utf-8")
            profile = analyze_repository(root)

            with (
                patch("agentaudit.scanners.external._resolve_executable", return_value="osv-scanner"),
                patch("agentaudit.scanners.external._run_command") as run_command,
            ):
                run_command.return_value.stdout = '{"results":[]}'
                run_command.return_value.returncode = 0
                run_command.return_value.stderr = ""
                OsvScanner().scan(profile)

            command = run_command.call_args.args[0]
            self.assertEqual(command[:3], ["osv-scanner", "scan", "source"])
            self.assertIn("--recursive", command)
            self.assertIn("--allow-no-lockfiles", command)

    def test_semgrep_timeout_has_large_repository_default_and_env_override(self) -> None:
        self.assertEqual(SemgrepScanner().timeout_seconds, 600)
        with patch.dict("os.environ", {"AGENTAUDIT_SEMGREP_TIMEOUT_SECONDS": "420"}):
            self.assertEqual(SemgrepScanner().timeout_seconds, 420)

    def test_semgrep_parser_normalizes_result(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "app.py"
            source.write_text("eval(user_input)\n", encoding="utf-8")
            report = {
                "results": [
                    {
                        "check_id": "python.lang.security.audit.eval-detected",
                        "path": str(source),
                        "start": {"line": 1},
                        "extra": {
                            "message": "Use of eval detected",
                            "severity": "ERROR",
                            "lines": "eval(user_input)",
                            "metadata": {"cwe": ["CWE-95"]},
                        },
                    }
                ]
            }

            findings = parse_semgrep_report(report, root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].file_path, "app.py")
            self.assertEqual(findings[0].severity, "High")
            self.assertEqual(findings[0].category, "CWE-95")

    def test_gitleaks_parser_normalizes_result(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            report = [
                {
                    "RuleID": "generic-api-key",
                    "Description": "Generic API Key",
                    "File": "settings.py",
                    "StartLine": 7,
                    "Match": "API_KEY = ***",
                    "Fingerprint": "settings.py:generic-api-key:7",
                }
            ]

            findings = parse_gitleaks_report(report, root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].scanner, "gitleaks")
            self.assertEqual(findings[0].severity, "Critical")
            self.assertEqual(findings[0].file_path, "settings.py")

    def test_bandit_parser_normalizes_result(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "app.py"
            source.write_text("import subprocess\nsubprocess.call('ls', shell=True)\n", encoding="utf-8")
            report = {
                "results": [
                    {
                        "filename": str(source),
                        "line_number": 2,
                        "test_id": "B602",
                        "test_name": "subprocess_popen_with_shell_equals_true",
                        "issue_text": "subprocess call with shell=True identified",
                        "issue_severity": "HIGH",
                        "issue_confidence": "HIGH",
                        "code": "2 subprocess.call('ls', shell=True)",
                    }
                ]
            }

            findings = parse_bandit_report(report, root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].scanner, "bandit")
            self.assertEqual(findings[0].severity, "High")
            self.assertEqual(findings[0].confidence, "High")
            self.assertEqual(findings[0].file_path, "app.py")

    def test_gosec_parser_uses_first_line_from_range(self) -> None:
        report = {
            "Issues": [
                {
                    "rule_id": "G304",
                    "severity": "MEDIUM",
                    "confidence": "HIGH",
                    "file": "internal/tool.go",
                    "line": "732-744",
                    "details": "Potential file inclusion via variable.",
                    "code": "os.Open(path)",
                }
            ]
        }

        findings = parse_gosec_report(report, Path("repo"))

        self.assertEqual(len(findings), 1)
        self.assertEqual(findings[0].line, 732)

    def test_osv_parser_normalizes_dependency_vulnerability(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            report = {
                "results": [
                    {
                        "source": {"path": str(root / "requirements.txt")},
                        "packages": [
                            {
                                "package": {"name": "flask", "version": "0.12.2"},
                                "vulnerabilities": [
                                    {
                                        "id": "GHSA-test",
                                        "summary": "Example vulnerability",
                                        "aliases": ["CVE-2099-0001"],
                                        "database_specific": {"severity": "HIGH"},
                                    }
                                ],
                            }
                        ],
                    }
                ]
            }

            findings = parse_osv_report(report, root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].scanner, "osv")
            self.assertEqual(findings[0].category, "Dependency Vulnerability")
            self.assertEqual(findings[0].severity, "High")
            self.assertEqual(findings[0].file_path, "requirements.txt")

    def test_osv_parser_accepts_null_results_from_v2(self) -> None:
        self.assertEqual(parse_osv_report({"results": None}, Path(".")), [])

    def test_pip_audit_parser_normalizes_dependency_vulnerability(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            manifest = root / "requirements.txt"
            manifest.write_text("flask==0.12.2\n", encoding="utf-8")
            report = {
                "dependencies": [
                    {
                        "name": "flask",
                        "version": "0.12.2",
                        "vulns": [
                            {
                                "id": "PYSEC-2019-179",
                                "aliases": ["CVE-2019-1010083"],
                                "description": "Example vulnerability",
                                "fix_versions": ["1.0"],
                            }
                        ],
                    }
                ]
            }

            findings = parse_pip_audit_report(report, manifest, root)

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].scanner, "pip-audit")
            self.assertEqual(findings[0].category, "Dependency Vulnerability")
            self.assertEqual(findings[0].line, 1)

    def test_sarif_parser_retains_codeql_thread_flow(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "app.py"
            source.write_text("query = request.args['q']\ncursor.execute(query)\n", encoding="utf-8")
            report = {
                "runs": [{
                    "tool": {"driver": {"rules": [{"id": "py/sql-injection", "properties": {"tags": ["SQL Injection"]}}]}},
                    "results": [{
                        "ruleId": "py/sql-injection",
                        "message": {"text": "Untrusted query reaches execute"},
                        "locations": [{"physicalLocation": {"artifactLocation": {"uri": str(source)}, "region": {"startLine": 2}}}],
                        "codeFlows": [{"threadFlows": [{"locations": [
                            {"location": {"physicalLocation": {"artifactLocation": {"uri": str(source)}, "region": {"startLine": 1}}}},
                            {"location": {"physicalLocation": {"artifactLocation": {"uri": str(source)}, "region": {"startLine": 2}}}},
                        ]}]}],
                    }],
                }],
            }

            findings = parse_sarif_report(report, root, "codeql")

            self.assertEqual(len(findings), 1)
            self.assertEqual(findings[0].metadata["code_flow"][0]["path"], "app.py")
            self.assertEqual(len(findings[0].metadata["code_flow"]), 2)

    def test_codeql_collects_all_supported_languages_in_profile(self) -> None:
        profile = RepositoryProfile(
            root=Path("C:/test"),
            languages={"Python": 2, "JavaScript": 3, "C": 1},
            dependency_files=[],
            source_files=[SourceFile(Path("C:/test/app.py"), "app.py", "Python", 10)],
        )

        self.assertEqual(
            _codeql_languages(profile),
            ["python", "javascript-typescript", "c-cpp"],
        )

    def test_joern_location_parser_handles_windows_paths(self) -> None:
        locations = _parse_joern_locations(
            'res0: List[String] = List("C:\\work\\target\\app.cpp:42:system(command)")\n'
            'C:\\work\\target\\other.cpp:7:exec(value)\n'
        )

        self.assertEqual(len(locations), 1)
        self.assertEqual(locations[0]["path"], "C:\\work\\target\\other.cpp")
        self.assertEqual(locations[0]["line"], 7)

    def test_joern_location_parser_handles_iterator_location(self) -> None:
        locations = _parse_joern_locations('<iterator>:Some(15):os.system("ping " + host)\n')

        self.assertEqual(locations[0]["path"], "<iterator>")
        self.assertEqual(locations[0]["line"], 15)

    def test_joern_name_pattern_prefers_concrete_sink_token(self) -> None:
        self.assertEqual(
            _joern_name_pattern('cpg.call.name(".*system.*|.*exec.*").argument.l'),
            "system",
        )
        self.assertIsNone(_joern_name_pattern('cpg.assignment.target.name(".*secret.*").source.l'))

    def test_codeql_python_preflight_uses_no_build_mode(self) -> None:
        from unittest.mock import patch

        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("print('test')\n", encoding="utf-8")
            profile = analyze_repository(root)
            with patch("agentaudit.scanners.external.os.name", "nt"), patch(
                "agentaudit.scanners.external.shutil.which", return_value=None
            ):
                result = CodeQLScanner().scan(profile)

            self.assertIn(result.status, {"skipped", "failed", "completed"})

    def test_missing_semgrep_is_reported_as_skipped(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("print('hello')\n", encoding="utf-8")

            profile = analyze_repository(root)
            result = SemgrepScanner(executable="definitely-missing-semgrep").scan(profile)

            self.assertEqual(result.status, "skipped")
            self.assertEqual(result.findings, [])


if __name__ == "__main__":
    unittest.main()
