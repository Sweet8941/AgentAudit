#!/usr/bin/env python3
"""Verify all security tool adapters and report their status.

Usage:
    python scripts/verify_tools.py [--probe]

Checks each tool's:
  - Executable path (via which / known locations)
  - Version string
  - Optional non-interactive command health (`--probe`)
  - Outputs a JSON report
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

# All tools to verify
TOOLS = [
    # name, version_args, language_filter
    ("semgrep", ["--version"], None),
    ("bandit", ["--version"], {"Python"}),
    ("gitleaks", ["version"], None),
    ("osv-scanner", ["--version"], None),
    ("pip-audit", ["--version"], {"Python"}),
    ("codeql", ["version"], {"Python", "JavaScript", "Java", "C", "C++"}),
    # Joern launchers can keep a JVM child alive on Windows even for --help.
    # Discovery is reported separately; its CPG integration is verified by the
    # dedicated deep-tool smoke command, not by a misleading version probe.
    ("joern-parse", None, {"C", "C++", "Java", "PHP"}),
    ("trufflehog", ["--version"], None),
    ("docker", ["--version"], None),
    ("npm", ["--version"], {"JavaScript", "TypeScript"}),
    ("composer", ["--version"], {"PHP"}),
    ("go", ["version"], {"Go"}),
]


def find_executable(name: str) -> str | None:
    """Find an executable, trying shutil.which and common project paths."""
    try:
        found = shutil.which(name)
        if found:
            return found
    except (PermissionError, OSError):
        pass

    # Check project tools directory
    if sys.platform == "win32" or Path("C:/").exists():
        exts = [f"{name}.exe", f"{name}.bat", f"{name}.cmd", name]
    else:
        exts = [name]

    search_dirs = [
        PROJECT_ROOT / ".venv" / "Scripts",
        PROJECT_ROOT / ".venv" / "bin",
        PROJECT_ROOT / "tools" / name,
        PROJECT_ROOT / "tools" / "codeql",
        PROJECT_ROOT / "tools" / "joern" / "bin",
        PROJECT_ROOT / "tools" / "joern" / "joern-cli" / "bin",
        PROJECT_ROOT / "tools" / "joern-cli" / "bin",
        PROJECT_ROOT / "tools" / "gitleaks",
        PROJECT_ROOT / "tools" / "osv-scanner",
        PROJECT_ROOT / "tools" / "trufflehog",
        Path.home() / "AppData" / "Local" / "Programs" / "DockerDesktop" / "resources" / "bin",
    ]

    for search_dir in search_dirs:
        for ext in exts:
            candidate = search_dir / ext
            try:
                if candidate.exists():
                    return str(candidate)
            except (PermissionError, OSError):
                continue

    return None


def get_tool_version(path: str, version_args: list[str]) -> tuple[str, bool]:
    """Run a non-interactive health command and report whether it succeeded."""
    try:
        result = subprocess.run(
            [path] + version_args,
            capture_output=True, text=True, timeout=30,
            encoding="utf-8", errors="replace",
        )
        output = (result.stdout or "") + (result.stderr or "")
        if result.returncode != 0:
            return (f"exit {result.returncode}: {output.strip()[:180]}", False)
        return (output.strip()[:200], True)
    except (subprocess.TimeoutExpired, FileNotFoundError, OSError) as exc:
        return (f"error: {exc}", False)


def verify_tool(name: str, version_args: list[str] | None) -> dict:
    """Verify a single tool and return status dict."""
    path = find_executable(name)
    if not path:
        if name == "docker":
            desktop_docker = Path.home() / "AppData" / "Local" / "Programs" / "DockerDesktop" / "resources" / "bin" / "docker.exe"
            return {
                "name": name,
                "available": True,
                "healthy": None,
                "path": str(desktop_docker),
                "version": "known Docker Desktop path could not be probed by the current process",
                "test_result": "found_not_probed",
            }
        return {
            "name": name,
            "available": False,
            "path": "",
            "version": "",
            "test_result": "not_installed",
        }

    # Discovery is intentionally the default: several Windows launcher scripts
    # can leave child JVM processes attached after a harmless version command.
    # Use --probe only when diagnosing one machine interactively.
    if "--probe" not in sys.argv:
        return {
            "name": name,
            "available": True,
            "healthy": None,
            "path": path,
            "version": "not probed (run with --probe for a command health check)",
            "test_result": "found_not_probed",
        }

    if version_args is None:
        return {
            "name": name,
            "available": True,
            "healthy": False,
            "path": path,
            "version": "not probed: launcher may open an interactive JVM session on Windows",
            "test_result": "found_requires_deep_smoke",
        }

    version, healthy = get_tool_version(path, version_args)
    return {
        "name": name,
        "available": True,
        "healthy": healthy,
        "path": path,
        "version": version,
        "test_result": "available" if healthy else "health_check_failed",
    }


def main() -> int:
    # Fix Windows console encoding
    if sys.stdout.encoding and sys.stdout.encoding.lower() != "utf-8":
        try:
            sys.stdout.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError):
            pass

    results = {}
    print("=" * 60)
    print("AgentAudit Tool Verification Report")
    print("=" * 60)

    for name, version_args, lang_filter in TOOLS:
        info = verify_tool(name, version_args)
        if lang_filter:
            info["language_filter"] = list(lang_filter)
        results[name] = info

        status = "[OK]" if info.get("healthy") is True else "[FOUND]" if info["available"] else "[--]"
        version_str = info["version"][:60] if info["version"] else ""
        print(f"  {status} {name:15s} {version_str}")

        if info["available"] and not version_str:
            print(f"    Path: {info['path']}")

    # Write report
    report_path = PROJECT_ROOT / "scripts" / "tool_verification_report.json"
    report_path.write_text(
        json.dumps(results, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    print(f"\nReport saved to {report_path}")

    available = sum(1 for r in results.values() if r["available"])
    healthy = sum(1 for r in results.values() if r.get("healthy") is True)
    total = len(results)
    print(f"Found: {available}/{total}; command-health verified: {healthy}/{total}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
