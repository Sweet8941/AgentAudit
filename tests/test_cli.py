from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.cli import build_parser


class CliTests(unittest.TestCase):
    def test_parser_accepts_serve_command(self) -> None:
        parser = build_parser()
        args = parser.parse_args(["serve", "--dir", "reports", "--port", "9000"])

        self.assertEqual(args.command, "serve")
        self.assertEqual(args.dir, "reports")
        self.assertEqual(args.port, 9000)

    def test_parser_accepts_siliconflow_for_batch_and_connectivity_check(self) -> None:
        parser = build_parser()

        batch_args = parser.parse_args([
            "batch", "targets.json", "--llm", "--llm-profile", "siliconflow",
        ])
        check_args = parser.parse_args(["llm-check", "--profile", "siliconflow"])

        self.assertEqual(batch_args.llm_profile, "siliconflow")
        self.assertEqual(check_args.profile, "siliconflow")

    def test_parser_accepts_runtime_smoke_command(self) -> None:
        parser = build_parser()
        args = parser.parse_args(["runtime-smoke", "gogs-main", "--out", "reports/smoke", "--wait", "300"])

        self.assertEqual(args.command, "runtime-smoke")
        self.assertEqual(args.target, "gogs-main")
        self.assertEqual(args.out, "reports/smoke")
        self.assertEqual(args.wait, 300)

    def test_parser_accepts_campaign_worker_command(self) -> None:
        parser = build_parser()
        args = parser.parse_args([
            "campaign-worker",
            "--campaign-dir",
            "reports/api/campaigns/deep5-test",
            "--project-root",
            ".",
        ])

        self.assertEqual(args.command, "campaign-worker")
        self.assertEqual(args.campaign_dir, "reports/api/campaigns/deep5-test")
        self.assertEqual(args.project_root, ".")


if __name__ == "__main__":
    unittest.main()
