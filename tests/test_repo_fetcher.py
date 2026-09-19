from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.repo_fetcher import (
    is_git_url,
    repository_cache_path,
    resolve_repository_target,
)


class RepoFetcherTests(unittest.TestCase):
    def test_is_git_url_accepts_github_and_gitlab(self) -> None:
        self.assertTrue(is_git_url("https://github.com/OpenVPN/openvpn"))
        self.assertTrue(is_git_url("https://gitlab.com/gitlab-org/gitlab"))
        self.assertFalse(is_git_url("C:/Users/Lenovo/Documents/AgentAudit"))

    def test_repository_cache_path_is_stable_and_safe(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            cache_dir = Path(temp_dir)
            first = repository_cache_path("https://github.com/OpenVPN/openvpn", cache_dir)
            second = repository_cache_path("https://github.com/OpenVPN/openvpn", cache_dir)

            self.assertEqual(first, second)
            self.assertEqual(first.parent, cache_dir.resolve())
            self.assertIn("github.com-openvpn-openvpn", first.name.lower())

    def test_resolve_local_path_does_not_clone(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            resolved = resolve_repository_target(str(root))

            self.assertEqual(resolved.path, root.resolve())
            self.assertFalse(resolved.fetched)


if __name__ == "__main__":
    unittest.main()
