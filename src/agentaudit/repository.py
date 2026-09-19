from __future__ import annotations

from collections import Counter
from pathlib import Path
import re

from .models import RepositoryProfile, SourceFile
from .analysis import analyze_data_flows
from .filtering import is_excluded_path
from .runtime import detect_runtime


LANGUAGE_BY_EXTENSION = {
    ".py": "Python",
    ".js": "JavaScript",
    ".jsx": "JavaScript",
    ".ts": "TypeScript",
    ".tsx": "TypeScript",
    ".php": "PHP",
    ".java": "Java",
    ".go": "Go",
    ".c": "C",
    ".h": "C/C++",
    ".hpp": "C/C++",
    ".cc": "C++",
    ".cpp": "C++",
    ".cs": "C#",
    ".rb": "Ruby",
    ".rs": "Rust",
    ".sh": "Shell",
    ".sql": "SQL",
}

DEPENDENCY_FILES = {
    "package.json",
    "package-lock.json",
    "pnpm-lock.yaml",
    "yarn.lock",
    "requirements.txt",
    "pyproject.toml",
    "poetry.lock",
    "Pipfile",
    "Pipfile.lock",
    "pom.xml",
    "build.gradle",
    "go.mod",
    "go.sum",
    "composer.json",
    "composer.lock",
    "Cargo.toml",
    "Cargo.lock",
}

IGNORED_DIRS = {
    ".git",
    ".hg",
    ".svn",
    ".venv",
    "venv",
    "env",
    "__pycache__",
    "node_modules",
    "vendor",
    "dist",
    "build",
    "target",
    "coverage",
    "tmp",
    "reports",
    "artifacts",
    "results",
    ".pytest_cache",
    ".mypy_cache",
    ".ruff_cache",
    ".tox",
    ".nox",
    ".eggs",
    ".idea",
    ".vscode",
    "docs",
    "examples",
    "fixtures",
    "__fixtures__",
}


def analyze_repository(root: Path) -> RepositoryProfile:
    resolved = root.expanduser().resolve()
    if not resolved.exists():
        raise FileNotFoundError(f"Project path does not exist: {resolved}")
    if not resolved.is_dir():
        raise NotADirectoryError(f"Project path is not a directory: {resolved}")

    ignore_patterns = _load_ignore_patterns(resolved)
    source_files = list(_iter_source_files(resolved, ignore_patterns))
    language_counts = Counter(file.language for file in source_files)
    dependency_files = _find_dependency_files(resolved, ignore_patterns)
    frameworks = _detect_frameworks(resolved, source_files, dependency_files)
    entry_points = _discover_entry_points(resolved, source_files)
    symbols = _discover_symbols(resolved, source_files)
    data_flows = analyze_data_flows(resolved, source_files)
    runtime = detect_runtime(resolved, source_files, dependency_files, frameworks, entry_points)

    return RepositoryProfile(
        root=resolved,
        languages=dict(sorted(language_counts.items())),
        dependency_files=dependency_files,
        source_files=source_files,
        frameworks=frameworks,
        entry_points=entry_points,
        symbols=symbols,
        data_flows=data_flows,
        runtime=runtime,
    )


def _iter_source_files(root: Path, ignore_patterns: tuple[str, ...] = ()) -> list[SourceFile]:
    files: list[SourceFile] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if _is_ignored(path, root, ignore_patterns):
            continue
        language = LANGUAGE_BY_EXTENSION.get(path.suffix.lower())
        if not language:
            continue
        files.append(
            SourceFile(
                path=path,
                relative_path=path.relative_to(root).as_posix(),
                language=language,
                size_bytes=path.stat().st_size,
            )
        )
    return sorted(files, key=lambda file: file.relative_path)


def _find_dependency_files(root: Path, ignore_patterns: tuple[str, ...] = ()) -> list[str]:
    found: list[str] = []
    for path in root.rglob("*"):
        if not path.is_file():
            continue
        if _is_ignored(path, root, ignore_patterns):
            continue
        if path.name in DEPENDENCY_FILES:
            found.append(path.relative_to(root).as_posix())
    return sorted(found)


def _is_ignored(path: Path, root: Path, ignore_patterns: tuple[str, ...] = ()) -> bool:
    try:
        relative_parts = path.relative_to(root).parts
    except ValueError:
        return True
    if any(part in IGNORED_DIRS for part in relative_parts):
        return True
    relative = Path(*relative_parts).as_posix()
    for pattern in ignore_patterns:
        normalized = pattern.rstrip("/")
        if relative == normalized or relative.startswith(normalized + "/"):
            return True
        if Path(relative).match(pattern):
            return True
    return False


def _load_ignore_patterns(root: Path) -> tuple[str, ...]:
    """Read simple project-local exclusions without requiring a separate dependency."""
    ignore_file = root / ".agentauditignore"
    if not ignore_file.is_file():
        return ()
    try:
        lines = ignore_file.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return ()
    return tuple(
        line.strip().replace("\\", "/")
        for line in lines
        if line.strip() and not line.lstrip().startswith("#")
    )


def _detect_frameworks(
    root: Path,
    source_files: list[SourceFile],
    dependency_files: list[str],
) -> list[str]:
    signals: set[str] = set()
    dependency_text = "\n".join(_safe_read(root / item) for item in dependency_files).lower()
    if "flask" in dependency_text:
        signals.add("Flask")
    if "django" in dependency_text:
        signals.add("Django")
    if "fastapi" in dependency_text:
        signals.add("FastAPI")
    if "express" in dependency_text:
        signals.add("Express")
    if "laravel" in dependency_text:
        signals.add("Laravel")
    if "spring-boot" in dependency_text or "springframework" in dependency_text:
        signals.add("Spring")

    sample_files = source_files[:200]
    for source_file in sample_files:
        text = _safe_read(source_file.path)
        if _has_framework_signal(text, "flask"):
            signals.add("Flask")
        if _has_framework_signal(text, "django"):
            signals.add("Django")
        if _has_framework_signal(text, "fastapi"):
            signals.add("FastAPI")
        if _has_framework_signal(text, "express"):
            signals.add("Express")
        if _has_framework_signal(text, "spring"):
            signals.add("Spring")
    return sorted(signals)


def _has_framework_signal(text: str, framework: str) -> bool:
    patterns = {
        "flask": r"^\s*(?:from\s+flask\s+import|import\s+flask\b)|^\s*@\w+\.route\s*\(",
        "django": r"^\s*(?:from\s+django\b|import\s+django\b)",
        "fastapi": r"^\s*(?:from\s+fastapi\s+import|import\s+fastapi\b)|^\s*\w+\s*=\s*FastAPI\s*\(",
        "express": r"^\s*(?:const|let|var)\s+\w+\s*=\s*require\s*\(\s*['\"]express['\"]\s*\)|^\s*import\s+.*\bexpress\b",
        "spring": r"^\s*@(?:RestController|RequestMapping|GetMapping|PostMapping|PutMapping|DeleteMapping)\b",
    }
    return bool(re.search(patterns[framework], text, flags=re.MULTILINE))


def _discover_entry_points(root: Path, source_files: list[SourceFile]) -> list[dict[str, object]]:
    patterns: list[tuple[str, set[str], re.Pattern[str]]] = [
        (
            "Flask route",
            {"Python"},
            re.compile(r"@(?:app|application|bp|blueprint|\w+_(?:app|bp|blueprint))\.route\((?P<route>[^)]*)\)"),
        ),
        (
            "FastAPI route",
            {"Python"},
            re.compile(r"@(?:app|application|api|router|\w+_(?:app|api|router))\.(?:get|post|put|delete|patch)\((?P<route>[^)]*)\)"),
        ),
        (
            "Express route",
            {"JavaScript", "TypeScript"},
            re.compile(
                r"\b(?:app|router)\.(?:get|post|put|delete|patch)\(\s*"
                r"(?P<route>(?:['\"]/|/|\[)[^,)]*)"
            ),
        ),
        ("Spring route", {"Java"}, re.compile(r"@(?:Get|Post|Put|Delete|Patch|Request)Mapping\((?P<route>[^)]*)\)")),
        ("PHP request", {"PHP"}, re.compile(r"\$_(?:GET|POST|REQUEST|COOKIE)\[[^\]]+\]")),
        ("CLI main", {"Python"}, re.compile(r"if\s+__name__\s*==\s*['\"]__main__['\"]")),
    ]
    entries: list[dict[str, object]] = []
    for source_file in source_files:
        # Runtime detection and exploit planning must only receive production
        # entry points, not routes declared in tests, demos, or fixtures.
        if is_excluded_path(source_file.relative_path):
            continue
        text = _safe_read(source_file.path)
        for line_number, line in enumerate(text.splitlines(), start=1):
            stripped_line = line.lstrip()
            if source_file.language in {"JavaScript", "TypeScript"} and stripped_line.startswith(("//", "/*", "*")):
                continue
            for entry_type, languages, pattern in patterns:
                if source_file.language not in languages:
                    continue
                match = pattern.search(line)
                if not match:
                    continue
                entries.append(
                    {
                        "type": entry_type,
                        "file": source_file.relative_path,
                        "line": line_number,
                        "signature": line.strip(),
                    }
                )
    return entries[:300]


def _discover_symbols(root: Path, source_files: list[SourceFile]) -> list[dict[str, object]]:
    patterns = {
        "Python": re.compile(r"^\s*(?:async\s+def|def|class)\s+(?P<name>[A-Za-z_][\w]*)"),
        "JavaScript": re.compile(r"\b(?:function\s+(?P<fn>[A-Za-z_$][\w$]*)|class\s+(?P<class>[A-Za-z_$][\w$]*))"),
        "TypeScript": re.compile(r"\b(?:function\s+(?P<fn>[A-Za-z_$][\w$]*)|class\s+(?P<class>[A-Za-z_$][\w$]*))"),
        "PHP": re.compile(r"\b(?:function|class)\s+(?P<name>[A-Za-z_][\w]*)"),
        "Java": re.compile(r"\b(?:class|interface|enum)\s+(?P<name>[A-Za-z_][\w]*)"),
        "Go": re.compile(r"^func\s+(?:\([^)]*\)\s*)?(?P<name>[A-Za-z_][\w]*)"),
    }
    symbols: list[dict[str, object]] = []
    for source_file in source_files:
        pattern = patterns.get(source_file.language)
        if not pattern:
            continue
        for line_number, line in enumerate(_safe_read(source_file.path).splitlines(), start=1):
            match = pattern.search(line)
            if not match:
                continue
            name = next((value for value in match.groupdict().values() if value), "")
            symbols.append(
                {
                    "name": name,
                    "file": source_file.relative_path,
                    "line": line_number,
                    "language": source_file.language,
                }
            )
    return symbols[:500]


def _safe_read(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return ""
