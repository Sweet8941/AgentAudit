from __future__ import annotations

import sys
import time
import unittest

from agentaudit.process import run_managed_process


class ManagedProcessTests(unittest.TestCase):
    def test_timeout_returns_when_descendant_keeps_output_pipe_open(self) -> None:
        child_code = "import time; time.sleep(15)"
        parent_code = (
            "import subprocess, sys, time; "
            "subprocess.Popen([sys.executable, '-c', sys.argv[1]]); "
            "print('partial', flush=True); time.sleep(15)"
        )
        started = time.monotonic()

        result = run_managed_process(
            [sys.executable, "-c", parent_code, child_code],
            timeout_seconds=2,
        )

        self.assertEqual(result.returncode, 124)
        self.assertIn("timed out", result.stderr)
        self.assertLess(time.monotonic() - started, 6)


if __name__ == "__main__":
    unittest.main()
