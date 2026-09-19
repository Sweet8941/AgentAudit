from __future__ import annotations

import re
from pathlib import Path

from agentaudit.models import Finding

EXCLUDED_DIR_PATTERNS = {
    "test", "tests", "testing", "__pycache__", ".git", ".svn", ".hg",
    "testdata", "dbtest",
    "node_modules", "vendor", "third_party", "external", "deps",
    "docs", "doc", "documentation", "examples", "example", "demo", "demos",
    "samples", "sample", "benchmarks", "benchmark",
    "fixtures", "fixture", "mocks", "stubs", "fakes",
    "build", "dist", "out", "target", "bin", "obj",
    ".venv", "venv", "env", ".tox", ".mypy_cache", ".pytest_cache",
    "migrations", "alembic",
}

EXCLUDED_FILE_SUFFIXES = (
    "_test.py", "_tests.py", "test_.py", ".test.js", ".spec.js",
    "Test.java", "_test.go", "_test.ts",
)

VENDORED_PATH_FRAGMENTS = (
    "/public/plugins/",
    "/public/assets/librejs/",
    "/public/js/libs/",
    "/static/vendor/",
    "/static_new/vendor/",
)

SECURITY_CATEGORIES = {
    "command injection", "sql injection", "xss", "cross-site scripting",
    "csrf", "cross-site request forgery", "path traversal", "directory traversal",
    "ssrf", "server-side request forgery", "ssti", "template injection",
    "xxe", "xml external entity", "ldap injection", "nosql injection",
    "rce", "remote code execution", "arbitrary file upload", "arbitrary file read",
    "insecure deserialization", "buffer overflow", "use-after-free",
    "integer overflow", "secret exposure", "hardcoded secret", "hardcoded credential",
    "credential exposure", "sensitive information exposure", "information leak",
    "authentication bypass", "permission bypass", "authorization bypass",
    "open redirect", "jwt misconfiguration", "weak cryptography",
    "insecure random", "weak password", "dangerous configuration",
    "cwe-78", "cwe-89", "cwe-22", "cwe-95", "cwe-798", "cwe-79",
    "cwe-352", "cwe-601", "cwe-611", "cwe-90", "cwe-74", "cwe-502",
    "cwe-918", "cwe-94", "cwe-434", "cwe-943", "cwe-285", "cwe-287",
    "cwe-200", "cwe-327", "cwe-330", "cwe-614", "cwe-732", "cwe-120",
    "cwe-416", "cwe-190", "cwe-521",
}

QUALITY_PREFIXES = {
    "B001", "B002", "B003", "B004", "B005", "B006", "B007",
    "B008", "B009", "B010", "B011", "B012", "B013", "B014",
    "B015", "B016", "B017", "B018", "B019", "B020", "B021",
    "B022", "B023", "B024", "B025", "B026", "B027", "B028",
    "B029", "B030", "B031", "B032", "B033", "B034", "B035",
    "B036", "B037", "B038", "B039", "B040", "B041", "B042",
    "B043", "B044", "B045", "B046", "B047", "B048", "B049",
    "B050", "B051", "B052", "B053", "B054", "B055", "B056",
    "B057", "B058", "B059", "B060", "B061", "B062", "B063",
    "B064", "B065", "B066", "B067", "B068", "B069", "B070",
    "B071", "B072", "B073", "B074", "B075", "B076", "B077",
    "B078", "B079", "B080", "B081", "B082", "B083", "B084",
    "B085", "B086", "B087", "B088", "B089", "B090", "B091",
    "B092", "B093", "B094", "B095", "B096", "B097", "B098", "B099",
}

QUALITY_KEYWORDS = {
    "code style", "complexity", "maintainability", "duplication",
    "unused import", "unused variable", "dead code", "naming convention",
    "magic number", "too many", "too few", "cognitive complexity",
    "cyclomatic complexity", "function length", "file length",
    "missing docstring", "type hint", "broad exception",
    "bare except", "generic except", "nosec", "assert",
    "debug", "print", "logging", "todo", "fixme", "hack",
}


def is_excluded_path(file_path: str) -> bool:
    path = file_path.replace("\\", "/")
    lowered = "/" + path.lower().lstrip("/")
    parts = path.lower().split("/")
    if any(part in EXCLUDED_DIR_PATTERNS for part in parts):
        return True
    if any(path.endswith(suffix) for suffix in EXCLUDED_FILE_SUFFIXES):
        return True
    if lowered.endswith((".min.js", ".min.css", ".bundle.js", ".map")):
        return True
    if any(fragment in lowered for fragment in VENDORED_PATH_FRAGMENTS):
        return True
    return False


def dedup_key(finding: Finding) -> str:
    category = _finding_family(finding.category)
    file_path = finding.file_path.replace("\\", "/").lower().strip("/")
    line = finding.line
    sink = ""
    code_flow = finding.metadata.get("code_flow")
    if code_flow and isinstance(code_flow, list) and code_flow:
        last = code_flow[-1]
        if isinstance(last, dict):
            sink = str(last.get("path", "")) + ":" + str(last.get("line", ""))
    return f"{category}|{file_path}|{line}|{sink}"


def _finding_family(category: str) -> str:
    normalized = category.strip().lower()
    cwe_map = {
        "cwe-78": "command-injection",
        "cwe-89": "sql-injection",
        "cwe-22": "path-traversal",
        "cwe-95": "unsafe-evaluation",
        "cwe-798": "secret-exposure",
        "cwe-79": "xss",
        "cwe-352": "csrf",
        "cwe-601": "open-redirect",
        "cwe-611": "xxe",
        "cwe-90": "ldap-injection",
        "cwe-74": "ssti",
        "cwe-502": "insecure-deserialization",
        "cwe-918": "ssrf",
        "cwe-94": "remote-code-execution",
        "cwe-434": "arbitrary-file-upload",
        "cwe-943": "nosql-injection",
        "cwe-285": "permission-bypass",
        "cwe-287": "authentication-bypass",
        "cwe-200": "sensitive-information-exposure",
        "cwe-327": "weak-cryptography",
        "cwe-330": "insecure-random",
        "cwe-614": "jwt-misconfiguration",
        "cwe-732": "dangerous-configuration",
        "cwe-120": "buffer-overflow",
        "cwe-416": "use-after-free",
        "cwe-190": "integer-overflow",
        "cwe-521": "weak-password",
    }
    cwe_match = re.match(r"^(cwe-\d+)", normalized)
    cwe_id = cwe_match.group(1) if cwe_match else normalized
    if cwe_id in cwe_map:
        return cwe_map[cwe_id]
    if cwe_id == "cwe-319":
        return "sensitive-information-exposure"
    if "command" in normalized or "shell" in normalized:
        return "command-injection"
    if "sql" in normalized or ("injection" in normalized and "query" in normalized):
        return "sql-injection"
    if "path" in normalized or "traversal" in normalized:
        return "path-traversal"
    if "eval" in normalized or "execution" in normalized:
        return "unsafe-evaluation"
    if "secret" in normalized or "credential" in normalized or "hardcoded" in normalized:
        return "secret-exposure"
    if "dependency" in normalized or "vulnerab" in normalized:
        return "dependency-vulnerability"
    if "xss" in normalized or "cross-site" in normalized:
        return "xss"
    if "ssrf" in normalized or "server-side request" in normalized:
        return "ssrf"
    if "csrf" in normalized or "cross-site request" in normalized:
        return "csrf"
    if "redirect" in normalized:
        return "open-redirect"
    if "xxe" in normalized or "xml entity" in normalized:
        return "xxe"
    if "deseriali" in normalized:
        return "insecure-deserialization"
    if "ssti" in normalized or "template injection" in normalized or "template-injection" in normalized:
        return "ssti"
    if "ldap" in normalized:
        return "ldap-injection"
    if "rce" in normalized or "remote code" in normalized:
        return "remote-code-execution"
    if "overflow" in normalized and "integer" in normalized:
        return "integer-overflow"
    if "overflow" in normalized and "buffer" in normalized:
        return "buffer-overflow"
    if "use-after-free" in normalized:
        return "use-after-free"
    if "jwt" in normalized:
        return "jwt-misconfiguration"
    if "crypto" in normalized or "cipher" in normalized or "hash" in normalized:
        return "weak-cryptography"
    if "password" in normalized or ("weak" in normalized and "auth" in normalized):
        return "weak-password"
    if "config" in normalized and ("debug" in normalized or "cors" in normalized):
        return "dangerous-configuration"
    if "upload" in normalized:
        return "arbitrary-file-upload"
    if "file read" in normalized:
        return "arbitrary-file-read"
    if "bypass" in normalized and "auth" in normalized:
        return "authentication-bypass"
    if "bypass" in normalized and "perm" in normalized:
        return "permission-bypass"
    if "exposure" in normalized or "leak" in normalized:
        return "sensitive-information-exposure"
    if "random" in normalized:
        return "insecure-random"
    return normalized


def filter_findings(findings: list[Finding], include_tests: bool = False) -> list[Finding]:
    return [
        finding
        for finding in findings
        if (include_tests or not is_excluded_path(finding.file_path))
        and not _is_low_value_noise(finding)
    ]


def _is_low_value_noise(finding: Finding) -> bool:
    category = finding.category.lower()
    title = finding.title.lower()
    suffix = Path(finding.file_path.lower()).suffix
    if category.startswith("cwe-319") and suffix in {".html", ".htm", ".md", ".txt", ".css"}:
        if "plaintext http url" in title or "link points" in title:
            return True
    if category == "unsafe evaluation" and re.search(r"\.[A-Za-z_][\w]*exec\s*\(", finding.snippet):
        return True
    return False


def dedup_findings(findings: list[Finding]) -> list[Finding]:
    grouped: dict[str, list[Finding]] = {}
    for finding in findings:
        key = dedup_key(finding)
        grouped.setdefault(key, []).append(finding)

    exact = [_merge_finding_group(group) for group in grouped.values()]
    unique = _merge_nearby_cross_scanner_findings(exact)
    severity_order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Info": 4}
    return sorted(
        unique,
        key=lambda item: (
            severity_order.get(item.severity, 99),
            item.file_path,
            item.line,
            item.title,
        ),
    )


def _merge_nearby_cross_scanner_findings(findings: list[Finding]) -> list[Finding]:
    merged: list[Finding] = []
    ordered = sorted(
        findings,
        key=lambda item: (
            item.file_path.replace("\\", "/").lower(),
            _finding_family(item.category),
            item.line,
        ),
    )
    for finding in ordered:
        match_index: int | None = None
        for index in range(len(merged) - 1, -1, -1):
            candidate = merged[index]
            if candidate.file_path.replace("\\", "/").lower() != finding.file_path.replace("\\", "/").lower():
                continue
            if _finding_family(candidate.category) != _finding_family(finding.category):
                continue
            if abs(candidate.line - finding.line) > 2:
                continue
            if _scanner_sources(candidate) & _scanner_sources(finding):
                continue
            match_index = index
            break
        if match_index is None:
            merged.append(finding)
        else:
            merged[match_index] = _merge_finding_group([merged[match_index], finding])
    return merged


def _scanner_sources(finding: Finding) -> set[str]:
    values = finding.metadata.get("scanner_sources")
    if isinstance(values, list):
        return {str(item) for item in values}
    return {finding.scanner}


def _merge_finding_group(group: list[Finding]) -> Finding:
    severity_order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3, "Info": 4}
    confidence_order = {"High": 0, "Medium": 1, "Low": 2}
    ordered = sorted(
        group,
        key=lambda item: (
            severity_order.get(item.severity, 99),
            confidence_order.get(item.confidence, 99),
            item.scanner,
            item.finding_id,
        ),
    )
    primary = ordered[0]
    scanners = sorted({scanner for item in group for scanner in _scanner_sources(item)})
    if len(group) == 1:
        return primary
    metadata = dict(primary.metadata)
    metadata["scanner_sources"] = scanners
    metadata["merged_finding_ids"] = [item.finding_id for item in ordered]
    metadata["evidence_by_scanner"] = {
        item.scanner: item.evidence[:500]
        for item in ordered
    }
    evidence = " | ".join(f"{item.scanner}: {item.evidence}" for item in ordered)
    return Finding(
        finding_id=primary.finding_id,
        title=primary.title,
        category=primary.category,
        severity=primary.severity,
        confidence="High" if len(scanners) >= 2 else primary.confidence,
        file_path=primary.file_path,
        line=primary.line,
        snippet=primary.snippet,
        evidence=evidence[:1500],
        recommendation=primary.recommendation,
        scanner="multi-scanner",
        metadata=metadata,
    )


def assign_triage_tiers(findings: list[Finding]) -> list[Finding]:
    """Attach deterministic priority tiers without hiding lower-ranked results."""
    severity_score = {"Critical": 5, "High": 4, "Medium": 2, "Low": 1, "Info": 0}
    confidence_score = {"High": 3, "Medium": 1, "Low": 0}
    ranked: list[Finding] = []
    for finding in findings:
        score = severity_score.get(finding.severity, 0) + confidence_score.get(finding.confidence, 0)
        sources = _scanner_sources(finding)
        if len(sources) >= 2:
            score += 2
        if finding.metadata.get("code_flow"):
            score += 2
        if finding.scanner in {"codeql", "joern"}:
            score += 1
        family = _finding_family(finding.category)
        if family in {"weak-cryptography", "sensitive-information-exposure"} and finding.confidence != "High":
            score -= 1
        tier = "priority" if score >= 8 else "review" if score >= 4 else "context"
        metadata = dict(finding.metadata)
        metadata.update({"triage_score": score, "triage_tier": tier})
        ranked.append(Finding(**{**finding.to_dict(), "metadata": metadata}))
    tier_order = {"priority": 0, "review": 1, "context": 2}
    return sorted(
        ranked,
        key=lambda item: (
            tier_order[item.metadata["triage_tier"]],
            -int(item.metadata["triage_score"]),
            item.file_path,
            item.line,
        ),
    )


def separate_quality_vs_security(findings: list[Finding]) -> tuple[list[Finding], list[Finding]]:
    security: list[Finding] = []
    quality: list[Finding] = []

    for finding in findings:
        if _is_quality_finding(finding):
            quality.append(finding)
        else:
            security.append(finding)

    return security, quality


def _is_quality_finding(finding: Finding) -> bool:
    category_lower = finding.category.lower().strip()
    title_lower = finding.title.lower().strip()

    for prefix in QUALITY_PREFIXES:
        if title_lower.startswith(prefix.lower()) or category_lower.startswith(prefix.lower()):
            return True

    if category_lower in SECURITY_CATEGORIES:
        return False

    for kw in QUALITY_KEYWORDS:
        if kw in category_lower or kw in title_lower:
            return True

    if _is_security_category(category_lower):
        return False

    if finding.severity in ("Info", "Low") and finding.confidence in ("Low",):
        return True

    return False


def _is_security_category(category: str) -> bool:
    security_indicators = {
        "injection", "overflow", "traversal", "xss", "ssrf", "csrf",
        "rce", "deseriali", "exposure", "bypass", "secret", "credential",
        "hardcoded", "upload", "redirect", "jwt", "crypto", "cipher",
        "password", "authentication", "authorization", "permission",
        "ssti", "xxe", "ldap", "nosql", "shell", "command",
    }
    for indicator in security_indicators:
        if indicator in category:
            return True
    return False
