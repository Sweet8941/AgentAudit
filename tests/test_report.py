from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.agents.review import HeuristicReviewAgent
from agentaudit.evidence import EvidenceObligationGenerator
from agentaudit.models import EvidenceLedgerEntry
from agentaudit.repository import analyze_repository
from agentaudit.report import write_reports
from agentaudit.scanners.rules import RuleBasedScanner
from agentaudit.validation.safe import SafeValidationGenerator


class ReportTests(unittest.TestCase):
    def test_write_reports_creates_json_markdown_and_html(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "project"
            output = Path(temp_dir) / "reports"
            root.mkdir()
            (root / "app.py").write_text("TOKEN = 'demo_secret_token_12345'\n", encoding="utf-8")

            profile = analyze_repository(root)
            scanner_result = RuleBasedScanner().scan(profile)
            reviews = HeuristicReviewAgent().review(profile, scanner_result.findings)
            validations = SafeValidationGenerator().generate(profile, scanner_result.findings, output)
            generator = EvidenceObligationGenerator()
            graphs = []
            ledger = []
            for finding in scanner_result.findings:
                graph, entries = generator.build_graph(profile, finding, reviews[0], validations[0])
                graphs.append(graph)
                ledger.extend(entries)
            paths = write_reports(
                profile,
                scanner_result.findings,
                output,
                [scanner_result],
                reviews,
                validations,
                graphs,
                ledger,
            )

            self.assertTrue(paths.json_path.exists())
            self.assertTrue(paths.markdown_path.exists())
            self.assertTrue(paths.html_path.exists())

            markdown = paths.markdown_path.read_text(encoding="utf-8")
            self.assertIn("AgentAudit-LookSec Audit Report", markdown)
            self.assertIn("## Findings", markdown)
            self.assertIn("Evidence obligation graph", markdown)
            self.assertIn("Automatic validation artifact", markdown)

            html = paths.html_path.read_text(encoding="utf-8")
            self.assertIn('id="report-data"', html)
            self.assertIn('id="evidence-graph"', html)
            self.assertIn("证据义务图（可视化）", html)
            self.assertIn("成本感知验证路径", html)
            self.assertIn("有限深度搜索", html)
            self.assertIn("工具 / Agent 证据链", html)
            self.assertIn("const severityLabel", html)
            self.assertIn("'Medium':'中危'", html)
            self.assertIn("summary-value", html)
            self.assertIn("overflow-wrap:anywhere", html)

            json_report = paths.json_path.read_text(encoding="utf-8")
            self.assertIn("scanner_runs", json_report)
            self.assertIn("reviews", json_report)
            self.assertIn("validations", json_report)
            self.assertIn("evidence_graphs", json_report)
            self.assertIn("evidence_ledger", json_report)

    def test_supplemental_evidence_is_retained_in_graph(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "project"
            root.mkdir()
            (root / "app.py").write_text("value = input()\n", encoding="utf-8")
            profile = analyze_repository(root)
            from agentaudit.models import Finding

            candidate = Finding(
                finding_id="f001",
                title="SQL candidate",
                category="SQL Injection",
                severity="High",
                confidence="Medium",
                file_path="app.py",
                line=1,
                snippet="cursor.execute(query)",
                evidence="scanner sink",
                recommendation="parameterize",
                scanner="test-scanner",
            )
            extra = EvidenceLedgerEntry(
                finding_id="f001",
                node_id="propagation",
                status="Supported",
                producer="ast-analysis-agent",
                evidence="input reaches query through function call chain",
                cost="low",
            )
            graph, ledger = EvidenceObligationGenerator().build_graph(
                profile,
                candidate,
                supplemental_entries=[extra],
            )
            self.assertIn(extra, ledger)
            node = next(item for item in graph.nodes if item.node_id == "propagation")
            self.assertEqual(node.status, "Supported")
            self.assertEqual(node.source, "ast-analysis-agent")

    def test_cross_file_flow_supports_command_injection_propagation(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "project"
            root.mkdir()
            (root / "helpers.py").write_text(
                "import os\n\n"
                "def execute_command(command):\n"
                "    return os.system('sh -c ' + command)\n",
                encoding="utf-8",
            )
            (root / "web.py").write_text(
                "from helpers import execute_command\n\n"
                "def handler(request):\n"
                "    return execute_command(request.args['cmd'])\n",
                encoding="utf-8",
            )
            profile = analyze_repository(root)
            finding = next(
                item
                for item in RuleBasedScanner().scan(profile).findings
                if item.category == "Command Injection"
            )

            graph, ledger = EvidenceObligationGenerator().build_graph(profile, finding)

            propagation = next(node for node in graph.nodes if node.node_id == "propagation")
            self.assertEqual(propagation.status, "Supported")
            self.assertIn("web.py", propagation.detail)
            self.assertIn("data-flow-agent", {item.producer for item in ledger})


if __name__ == "__main__":
    unittest.main()
