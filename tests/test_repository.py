from __future__ import annotations

import sys
import tempfile
import unittest
from dataclasses import replace
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agentaudit.repository import analyze_repository
from agentaudit.runtime import _parse_go_version, _render_dockerfile, detect_runtime


class RepositoryAnalysisTests(unittest.TestCase):
    def test_entry_point_discovery_rejects_mock_patch_and_test_routes(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "from fastapi import FastAPI\n"
                "app = FastAPI()\n"
                "@app.patch('/users/{user_id}')\n"
                "def update_user(user_id): ...\n"
                "@mock.patch('service.call')\n"
                "def helper(call): ...\n",
                encoding="utf-8",
            )
            tests_dir = root / "tests"
            tests_dir.mkdir()
            (tests_dir / "test_routes.py").write_text(
                "@app.get('/test-only')\n"
                "def test_route(): ...\n",
                encoding="utf-8",
            )

            profile = analyze_repository(root)

            self.assertEqual(len(profile.entry_points), 1)
            self.assertEqual(profile.entry_points[0]["type"], "FastAPI route")
            self.assertEqual(profile.entry_points[0]["file"], "app.py")
            self.assertIn("@app.patch", profile.entry_points[0]["signature"])

    def test_express_entry_points_require_route_like_first_argument(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.js").write_text(
                "app.get('query parser fn');\n"
                "// app.get('/comment-only', handler);\n"
                "app.get('/users/:id', handler);\n"
                "router.post(/^\\/api\\//, handler);\n",
                encoding="utf-8",
            )

            profile = analyze_repository(root)

            self.assertEqual(len(profile.entry_points), 2)
            self.assertTrue(all(item["type"] == "Express route" for item in profile.entry_points))
            self.assertTrue(all("query parser fn" not in item["signature"] for item in profile.entry_points))

    def test_php_installer_gets_ephemeral_writable_runtime(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "maccms10-master"
            (root / "application" / "data").mkdir(parents=True)
            (root / "runtime").mkdir()
            (root / "vendor").mkdir()
            (root / "install.php").write_text("<?php echo 'install';", encoding="utf-8")
            (root / "index.php").write_text("<?php echo 'index';", encoding="utf-8")
            (root / "composer.json").write_text("{}", encoding="utf-8")

            profile = analyze_repository(root)
            runtime = profile.runtime
            self.assertEqual(runtime["runtime_adapter"], "php-install-sandbox")
            self.assertEqual(runtime["framework"], "MacCMS/ThinkPHP")
            self.assertEqual(runtime["writable_paths"], ["/app/runtime", "/app/application/data"])

            dockerfile = _render_dockerfile(profile)
            self.assertNotIn("getcomposer.org", dockerfile)

    def test_analyze_repository_detects_language_and_dependencies(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("print('hello')\n", encoding="utf-8")
            (root / "requirements.txt").write_text("flask\n", encoding="utf-8")

            profile = analyze_repository(root)

            self.assertEqual(profile.languages, {"Python": 1})
            self.assertEqual(profile.dependency_files, ["requirements.txt"])
            self.assertEqual(profile.source_files[0].relative_path, "app.py")

    def test_analyze_repository_records_python_source_to_sink_flow(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "import os\n\ndef ping(host):\n    return os.system('ping ' + host)\n",
                encoding="utf-8",
            )

            profile = analyze_repository(root)

            self.assertTrue(profile.data_flows)
            self.assertIn("os.system", {flow.get("sink") for flow in profile.data_flows})
            self.assertTrue(any(flow.get("type") == "source_to_sink" for flow in profile.data_flows))

    def test_analyze_repository_excludes_virtualenv_and_generated_reports(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("print('production')\n", encoding="utf-8")
            (root / ".venv" / "Lib").mkdir(parents=True)
            (root / ".venv" / "Lib" / "dependency.py").write_text("from flask import Flask\n", encoding="utf-8")
            (root / "reports" / "validation").mkdir(parents=True)
            (root / "reports" / "validation" / "generated.py").write_text("eval(user_input)\n", encoding="utf-8")
            (root / "examples" / "demo.py").parent.mkdir(parents=True)
            (root / "examples" / "demo.py").write_text("eval(user_input)\n", encoding="utf-8")

            profile = analyze_repository(root)

            self.assertEqual([item.relative_path for item in profile.source_files], ["app.py"])
            self.assertEqual(profile.frameworks, [])

    def test_project_ignore_file_excludes_configured_directory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text("print('production')\n", encoding="utf-8")
            (root / "generated").mkdir()
            (root / "generated" / "vendor.py").write_text("from django import forms\n", encoding="utf-8")
            (root / ".agentauditignore").write_text("generated/\n", encoding="utf-8")

            profile = analyze_repository(root)

            self.assertEqual([item.relative_path for item in profile.source_files], ["app.py"])
            self.assertEqual(profile.frameworks, [])

    def test_runtime_detection_does_not_treat_framework_detector_source_as_flask_app(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            source = root / "detector.py"
            source.write_text('needle = "Flask("\n', encoding="utf-8")

            profile = analyze_repository(root)
            runtime = detect_runtime(
                root,
                profile.source_files,
                profile.dependency_files,
                profile.frameworks,
                profile.entry_points,
            )

            self.assertEqual(runtime["kind"], "unknown")

    def test_runtime_detection_uses_flask_application_factory(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            app_dir = root / "src" / "demo"
            app_dir.mkdir(parents=True)
            (app_dir / "app.py").write_text(
                "from flask import Flask\n\n"
                "def create_app(config=None):\n"
                "    app = Flask(__name__)\n"
                "    return app\n",
                encoding="utf-8",
            )
            (root / "requirements.txt").write_text("flask\n", encoding="utf-8")

            profile = analyze_repository(root)
            runtime = detect_runtime(
                root,
                profile.source_files,
                profile.dependency_files,
                profile.frameworks,
                profile.entry_points,
            )

            self.assertEqual(runtime["framework"], "Flask")
            self.assertEqual(
                runtime["start_command"],
                "python -m flask --app src.demo.app:create_app run --host 0.0.0.0 --port 8000",
            )

    def test_runtime_detection_does_not_treat_flask_library_module_as_service(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "app.py").write_text(
                "from flask import Flask\n\n"
                "def create_jinja_environment(self):\n"
                "    \"\"\"A framework helper, not an application factory.\"\"\"\n"
                "    return object()\n",
                encoding="utf-8",
            )
            (root / "requirements.txt").write_text("flask\n", encoding="utf-8")

            profile = analyze_repository(root)
            runtime = detect_runtime(
                root,
                profile.source_files,
                profile.dependency_files,
                profile.frameworks,
                profile.entry_points,
            )

            self.assertEqual(runtime["kind"], "unknown")

    def test_runtime_detection_detects_go_service_and_dockerfile_without_go_sum(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir) / "gogs-main"
            root.mkdir()
            (root / "go.mod").write_text("module example.com/demo\n\ngo 1.22\n", encoding="utf-8")
            gogs_cmd = root / "cmd" / "gogs"
            gogs_cmd.mkdir(parents=True)
            (gogs_cmd / "main.go").write_text(
                "package main\n\nfunc main() {}\n",
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            runtime = detect_runtime(
                root,
                profile.source_files,
                profile.dependency_files,
                profile.frameworks,
                profile.entry_points,
            )
            profile = replace(profile, runtime=runtime)

            self.assertEqual(runtime["kind"], "go")
            self.assertEqual(runtime["start_command"], "go run ./cmd/gogs web")
            self.assertEqual(runtime["go_entry"], "./cmd/gogs")
            self.assertEqual(runtime["runtime_adapter"], "gogs-ephemeral-sqlite")
            self.assertEqual(runtime["port"], 3000)
            dockerfile = _render_dockerfile(profile)
            self.assertIn("COPY go.mod /app/", dockerfile)
            self.assertNotIn("COPY go.mod go.sum /app/", dockerfile)
            self.assertIn("GOCACHE=/tmp/go-build", dockerfile)
            self.assertIn("GOTMPDIR=/tmp", dockerfile)
            self.assertIn("GOPATH=/opt/agentaudit-go", dockerfile)
            self.assertIn("/opt/agentaudit-go/pkg/sumdb", dockerfile)
            self.assertNotIn("GONOSUMDB", dockerfile)
            self.assertIn("RUN go build -o /usr/local/bin/agentaudit-target ./cmd/gogs", dockerfile)
            self.assertIn("RUN_USER = root", dockerfile)
            self.assertIn("APP_DATA_PATH = /tmp/agentaudit-gogs/data", dockerfile)
            self.assertIn("TYPE = sqlite3", dockerfile)
            self.assertNotIn("DB_TYPE = sqlite3", dockerfile)
            self.assertIn("/proc/sys/kernel/random/uuid", dockerfile)
            self.assertIn("SECRET_KEY = %s", dockerfile)
            self.assertNotIn("agentaudit-ephemeral-not-secret", dockerfile)
            self.assertIn("web --config /tmp/agentaudit-gogs/custom/conf/app.ini", dockerfile)
            self.assertIn('CMD ["/usr/local/bin/agentaudit-gogs-entrypoint"]', dockerfile)

    def test_go_version_preserves_declared_patch_for_toolchain_selection(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "go.mod").write_text("module example.com/demo\n\ngo 1.26.0\n", encoding="utf-8")

            self.assertEqual(_parse_go_version(root), "1.26.0")

    def test_analyze_repository_links_cross_file_input_to_sink(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            (root / "helpers.py").write_text(
                "import os\n\n"
                "def execute_command(command):\n"
                "    return os.system(command)\n",
                encoding="utf-8",
            )
            (root / "web.py").write_text(
                "from helpers import execute_command\n\n"
                "def handler(request):\n"
                "    return execute_command(request.args['cmd'])\n",
                encoding="utf-8",
            )

            profile = analyze_repository(root)
            cross_flow = next(
                flow for flow in profile.data_flows
                if flow.get("type") == "cross_file_source_to_sink"
            )

            self.assertEqual(cross_flow["file"], "helpers.py")
            self.assertEqual(cross_flow["source_file"], "web.py")
            self.assertEqual(cross_flow["sink"], "os.system")


if __name__ == "__main__":
    unittest.main()
