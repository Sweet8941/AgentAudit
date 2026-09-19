#!/usr/bin/env python3
"""
Sandyaa baseline emulator.
Replicates Sandyaa's 3-round recursive analysis (context → detection → verification)
using DeepSeek's OpenAI-compatible API directly, bypassing the broken Claude Code path.
"""
import os, sys, time, json, requests, glob, textwrap
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed

API_KEY = "sk-288687f1f56b4f20a9c3287a74a404b0"
BASE_URL = "https://api.deepseek.com"
MODEL = "deepseek-chat"
MAX_TOKENS = 8192
TIMEOUT = 480

CHECKOUTS = Path("/mnt/e/Code/semester6/AgentAudit/1/AgentAudit/datasets/ground-truth/checkouts")
OUT_ROOT = Path("/mnt/e/Code/semester6/AgentAudit/1/AgentAudit/datasets/repos/sandyaa")

TARGETS = [
    {"name": "Django-4.0.3-vulnerable", "checkout": "django-vulnerable", "pair": "django", "role": "vulnerable", "lang": "Python"},
    {"name": "Django-4.0.4-patched",    "checkout": "django-patched",    "pair": "django", "role": "patched",    "lang": "Python"},
    {"name": "Express-4.19.1-vulnerable","checkout": "express-vulnerable","pair": "express","role": "vulnerable", "lang": "JavaScript"},
    {"name": "Express-4.19.2-patched",   "checkout": "express-patched",  "pair": "express","role": "patched",    "lang": "JavaScript"},
    {"name": "Gogs-0.13.3-vulnerable",   "checkout": "gogs-vulnerable",  "pair": "gogs",   "role": "vulnerable", "lang": "Go"},
    {"name": "Gogs-0.13.4-patched",      "checkout": "gogs-patched",     "pair": "gogs",   "role": "patched",    "lang": "Go"},
]

SECURITY_EXTENSIONS = {
    '.py', '.js', '.ts', '.jsx', '.tsx', '.go', '.php', '.rb', '.java',
    '.c', '.cpp', '.h', '.hpp', '.cs', '.rs', '.swift', '.kt',
    '.yaml', '.yml', '.json', '.xml', '.toml', '.cfg', '.ini', '.conf', '.env',
}

SECURITY_KEYWORDS = [
    'auth', 'login', 'session', 'token', 'crypto', 'password', 'secret',
    'admin', 'permission', 'role', 'access', 'sanitiz', 'valid', 'exec',
    'eval', 'sql', 'query', 'upload', 'file', 'handler', 'route', 'api',
    'middleware', 'security', 'inject', 'xss', 'csrf', 'ssrf', 'rce',
    'deserial', 'serial', 'shell', 'command', 'system', 'subprocess',
    'os.', 'open', 'read', 'write', 'delete', 'render', 'template',
]

def collect_code(target_dir, lang, max_files=25, max_chars_per_file=2000, max_total=80000):
    """Collect security-relevant source files, prioritized by keyword scoring."""
    target = Path(target_dir)
    all_files = []
    skip_dirs = {'.git', 'node_modules', 'vendor', '__pycache__', '.venv', 'migrations', 'static', 'locale'}
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in skip_dirs and not d.startswith('.')]
        for fname in files:
            ext = os.path.splitext(fname)[1]
            if ext in SECURITY_EXTENSIONS:
                all_files.append(os.path.join(root, fname))

    scored = []
    for fpath in all_files:
        try:
            rel = os.path.relpath(fpath, str(target))
            if '/test' in rel.lower():
                continue
            score = sum(1 for kw in SECURITY_KEYWORDS if kw in rel.lower())
            scored.append((score, fpath, rel))
        except ValueError:
            continue

    scored.sort(key=lambda x: -x[0])

    result = {}
    total_chars = 0
    for score, fpath, rel in scored:
        if len(result) >= max_files or total_chars >= max_total:
            break
        try:
            content = Path(fpath).read_text(errors='replace')[:max_chars_per_file]
            result[rel] = content
            total_chars += len(content)
        except:
            continue

    return result

def call_deepseek(system_prompt, user_prompt):
    """Call DeepSeek API."""
    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": MODEL,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "max_tokens": MAX_TOKENS,
        "temperature": 0.1,
    }
    r = requests.post(f"{BASE_URL}/chat/completions", headers=headers, json=payload, timeout=TIMEOUT)
    r.raise_for_status()
    data = r.json()
    content = data["choices"][0]["message"]["content"]
    usage = data.get("usage", {})
    return content, usage

def round1_context(code_dict, lang, target_name):
    """Round 1: Context Building - map entry points, data flows, trust boundaries."""
    code_section = "\n\n".join(
        f"### {path}\n```\n{content}\n```" for path, content in code_dict.items()
    )
    system = textwrap.dedent("""\
        You are a security code auditor performing context building for a codebase analysis.
        Your job is to identify entry points, trust boundaries, and data flows from source code.
        Be thorough but concise. Focus on security-relevant patterns.
        Output ONLY valid JSON, no markdown fences.""")

    user = textwrap.dedent(f"""\
        Analyze the following {lang} codebase for security context.

        Target: {target_name}

        ## Source Code ({len(code_dict)} files)

        {code_section}

        ## Task
        Build a security context map:
        1. Entry points (HTTP handlers, CLI args, file inputs, IPC)
        2. Trust boundaries (user input, network, filesystem, process)
        3. Data flows from sources to sensitive sinks
        4. Authentication and authorization patterns
        5. Dangerous function calls (exec, eval, SQL, file ops)

        Output JSON with this structure:
        {{
          "entry_points": [{{"location": "file:line", "type": "http/cli/api", "description": "..."}}],
          "trust_boundaries": [{{"location": "file:line", "type": "user_input|network|...", "validation": "none|partial|full"}}],
          "data_flows": [{{"source": "file:line", "sink": "file:line", "tainted": true/false, "path": "..."}}],
          "dangerous_calls": [{{"location": "file:line", "function": "exec/sql/query", "user_controlled": true/false}}],
          "auth_patterns": [{{"location": "file:line", "type": "login/session/token", "weakness": "..."}}]
        }}""")

    return call_deepseek(system, user)

def round2_detection(code_dict, context_json, lang, target_name):
    """Round 2: Vulnerability Detection - find real exploitable bugs."""
    code_section = "\n\n".join(
        f"### {path}\n```\n{content}\n```" for path, content in list(code_dict.items())[:25]
    )
    system = textwrap.dedent("""\
        You are a world-class security researcher performing vulnerability detection.
        CRITICAL: Report ONLY high-confidence vulnerabilities you can PROVE with concrete evidence.
        DO NOT report: theoretical risks, "could be exploited if...", missing validation without impact.
        REQUIRE for each finding:
        - Exact file path and line number
        - Concrete attack path from user input to vulnerability
        - Real code snippet as evidence
        - Specific exploit steps
        Output ONLY valid JSON, no markdown fences.""")

    user = textwrap.dedent(f"""\
        Detect vulnerabilities in this {lang} codebase.

        Target: {target_name}

        ## Security Context (from Round 1)
        {context_json[:6000]}

        ## Source Code ({len(code_dict)} files, showing top 25)

        {code_section}

        ## Task
        Find REAL, EXPLOITABLE vulnerabilities. For each:
        1. Exact file:line where the bug exists
        2. How an attacker reaches it (entry point)
        3. Complete data flow from attacker input to vulnerable code
        4. Concrete attack steps
        5. Real code snippet as evidence

        Output JSON:
        {{
          "vulnerabilities": [
            {{
              "id": "VULN-001",
              "title": "short descriptive title",
              "cwe": "CWE-XXX",
              "severity": "critical|high|medium|low",
              "file": "path/to/file",
              "line": 42,
              "entry_point": "how attacker triggers this",
              "data_flow": "source -> ... -> sink",
              "attack_steps": ["step1", "step2"],
              "evidence": "code snippet",
              "confidence": 0.0-1.0,
              "attacker_controlled": true/false
            }}
          ]
        }}""")

    return call_deepseek(system, user)

def round3_verification(vulns_json, code_dict, lang, target_name):
    """Round 3: Verification - filter false positives, verify remaining findings."""
    system = textwrap.dedent("""\
        You are a security verification expert. Your job is to independently verify vulnerability
        findings and filter out false positives. Be skeptical - only confirm what you can PROVE.
        For each finding, check:
        1. Does the file and line number actually exist and contain the claimed code?
        2. Is there really a path from attacker input to the vulnerable code?
        3. Are there any sanitizers, validators, or guards that prevent exploitation?
        4. Is the severity rating appropriate?
        Output ONLY valid JSON, no markdown fences.""")

    user = textwrap.dedent(f"""\
        Verify these vulnerability findings for {target_name} ({lang}).

        ## Reported Vulnerabilities
        {vulns_json[:6000]}

        ## Source Code Context (for verification)
        {chr(10).join(f"### {p}{chr(10)}```{chr(10)}{c[:500]}{chr(10)}```" for p, c in list(code_dict.items())[:20])}

        ## Task
        For each vulnerability, determine: CONFIRMED, LIKELY, or FALSE_POSITIVE.
        Provide your reasoning.

        Output JSON:
        {{
          "verified": [
            {{
              "original_id": "VULN-001",
              "verdict": "CONFIRMED|LIKELY|FALSE_POSITIVE",
              "reasoning": "why confirmed or rejected",
              "adjusted_severity": "critical|high|medium|low",
              "adjusted_confidence": 0.0-1.0
            }}
          ],
          "summary": {{
            "total_reported": 0,
            "confirmed": 0,
            "likely": 0,
            "false_positives": 0
          }}
        }}""")

    return call_deepseek(system, user)

def run_target(target):
    """Run Sandyaa 3-round analysis on a single target."""
    name = target["name"]
    checkout = target["checkout"]
    lang = target["lang"]
    target_dir = CHECKOUTS / checkout
    out_dir = OUT_ROOT / name

    if not target_dir.exists():
        return {"target": name, "status": "error", "error": f"Missing: {target_dir}"}

    out_dir.mkdir(parents=True, exist_ok=True)
    print(f"\n{'='*60}\n  Sandyaa: {name} ({lang}, {target['role']})\n{'='*60}", flush=True)

    total_usage = {"prompt_tokens": 0, "completion_tokens": 0}
    start = time.time()

    try:
        # Collect code
        print("  Collecting source files...", flush=True)
        code_dict = collect_code(target_dir, lang)
        print(f"  Collected {len(code_dict)} files", flush=True)

        if not code_dict:
            return {"target": name, "status": "error", "error": "No source files found"}

        # Round 1: Context Building
        print("  Round 1: Context building...", flush=True)
        ctx_content, ctx_usage = round1_context(code_dict, lang, name)
        total_usage["prompt_tokens"] += ctx_usage.get("prompt_tokens", 0)
        total_usage["completion_tokens"] += ctx_usage.get("completion_tokens", 0)
        with open(out_dir / "round1-context.json", "w") as f:
            json.dump({"raw": ctx_content}, f, ensure_ascii=False, indent=2)
        print(f"  Round 1 done ({ctx_usage.get('completion_tokens',0)} tokens)", flush=True)

        # Round 2: Vulnerability Detection
        print("  Round 2: Vulnerability detection...", flush=True)
        det_content, det_usage = round2_detection(code_dict, ctx_content, lang, name)
        total_usage["prompt_tokens"] += det_usage.get("prompt_tokens", 0)
        total_usage["completion_tokens"] += det_usage.get("completion_tokens", 0)
        with open(out_dir / "round2-detection.json", "w") as f:
            json.dump({"raw": det_content}, f, ensure_ascii=False, indent=2)
        print(f"  Round 2 done ({det_usage.get('completion_tokens',0)} tokens)", flush=True)

        # Round 3: Verification
        print("  Round 3: Verification...", flush=True)
        ver_content, ver_usage = round3_verification(det_content, code_dict, lang, name)
        total_usage["prompt_tokens"] += ver_usage.get("prompt_tokens", 0)
        total_usage["completion_tokens"] += ver_usage.get("completion_tokens", 0)
        with open(out_dir / "round3-verification.json", "w") as f:
            json.dump({"raw": ver_content}, f, ensure_ascii=False, indent=2)
        print(f"  Round 3 done ({ver_usage.get('completion_tokens',0)} tokens)", flush=True)

        # Parse final findings
        findings = parse_findings(det_content, ver_content)

        # Save consolidated results
        elapsed = int(time.time() - start)
        result = {
            "target": name,
            "pair": target["pair"],
            "role": target["role"],
            "language": lang,
            "status": "completed",
            "findings_count": len(findings),
            "findings": findings,
            "llm_usage": total_usage,
            "elapsed_seconds": elapsed,
            "provider": "DeepSeek official",
            "model": MODEL,
            "method": "sandyaa-emulator-3round",
        }
        with open(out_dir / "result.json", "w") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        with open(out_dir / "findings.json", "w") as f:
            json.dump(findings, f, ensure_ascii=False, indent=2)

        # Generate markdown report
        report_md = generate_report(name, target, findings, elapsed, total_usage)
        with open(out_dir / "report.md", "w") as f:
            f.write(report_md)

        print(f"  Done: {len(findings)} findings in {elapsed}s", flush=True)
        return result

    except Exception as e:
        elapsed = int(time.time() - start)
        result = {"target": name, "status": "error", "error": str(e),
                  "elapsed_seconds": elapsed, "llm_usage": total_usage}
        with open(out_dir / "result.json", "w") as f:
            json.dump(result, f, ensure_ascii=False, indent=2)
        print(f"  ERROR: {e}", flush=True)
        return result

def parse_findings(detection_raw, verification_raw):
    """Parse detection + verification into consolidated findings."""
    det_vulns = []
    ver_dict = {}

    # Parse detection
    try:
        det_json = extract_json(detection_raw)
        det_vulns = det_json.get("vulnerabilities", [])
    except:
        pass

    # Parse verification
    try:
        ver_json = extract_json(verification_raw)
        for v in ver_json.get("verified", []):
            ver_dict[v.get("original_id", "")] = v
    except:
        pass

    findings = []
    for vuln in det_vulns:
        vid = vuln.get("id", "")
        ver = ver_dict.get(vid, {})
        verdict = ver.get("verdict", "LIKELY")
        if verdict == "FALSE_POSITIVE":
            continue
        findings.append({
            "id": vid,
            "title": vuln.get("title", ""),
            "cwe": vuln.get("cwe", ""),
            "severity": ver.get("adjusted_severity", vuln.get("severity", "medium")),
            "confidence": ver.get("adjusted_confidence", vuln.get("confidence", 0.5)),
            "file": vuln.get("file", ""),
            "line": vuln.get("line", 0),
            "entry_point": vuln.get("entry_point", ""),
            "data_flow": vuln.get("data_flow", ""),
            "attack_steps": vuln.get("attack_steps", []),
            "evidence": vuln.get("evidence", ""),
            "verdict": verdict,
            "verdict_reasoning": ver.get("reasoning", ""),
        })

    return findings

def extract_json(text):
    """Extract JSON from text that may contain markdown fences or other noise."""
    # Try code block first
    import re
    m = re.search(r'```(?:json)?\s*\n([\s\S]*?)\n```', text)
    if m:
        try:
            return json.loads(m.group(1))
        except:
            pass

    # Try finding balanced braces
    depth = 0
    start = -1
    for i, ch in enumerate(text):
        if ch == '{':
            if depth == 0:
                start = i
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth == 0 and start >= 0:
                try:
                    return json.loads(text[start:i+1])
                except:
                    start = -1

    return {}

def generate_report(name, target, findings, elapsed, usage):
    """Generate markdown audit report."""
    lines = [
        f"# Sandyaa Security Audit Report",
        f"",
        f"**Target**: {name}",
        f"**Language**: {target['lang']}",
        f"**Role**: {target['role']}",
        f"**Provider**: DeepSeek official ({MODEL})",
        f"**Method**: sandyaa-emulator-3round",
        f"**Duration**: {elapsed}s",
        f"**Total Findings**: {len(findings)}",
        f"",
    ]

    # Severity distribution
    sev_counts = {}
    for f in findings:
        s = f.get("severity", "unknown")
        sev_counts[s] = sev_counts.get(s, 0) + 1
    lines.append("## Severity Distribution")
    lines.append("")
    for sev in ["critical", "high", "medium", "low"]:
        lines.append(f"- {sev.capitalize()}: {sev_counts.get(sev, 0)}")
    lines.append("")

    # Findings detail
    lines.append("## Findings")
    lines.append("")
    for f in findings:
        lines.append(f"### {f.get('id', '?')}: {f.get('title', 'Untitled')}")
        lines.append(f"- **CWE**: {f.get('cwe', 'N/A')}")
        lines.append(f"- **Severity**: {f.get('severity', 'unknown')}")
        lines.append(f"- **Confidence**: {f.get('confidence', 0)}")
        lines.append(f"- **Verdict**: {f.get('verdict', 'N/A')}")
        lines.append(f"- **File**: {f.get('file', 'N/A')}:{f.get('line', 0)}")
        lines.append(f"- **Entry Point**: {f.get('entry_point', 'N/A')}")
        lines.append(f"- **Data Flow**: {f.get('data_flow', 'N/A')}")
        if f.get("attack_steps"):
            lines.append(f"- **Attack Steps**: {'; '.join(f['attack_steps'])}")
        if f.get("verdict_reasoning"):
            lines.append(f"- **Verification**: {f['verdict_reasoning']}")
        lines.append("")

    # LLM usage
    lines.append("## LLM Usage")
    lines.append(f"- Prompt tokens: {usage.get('prompt_tokens', 0):,}")
    lines.append(f"- Completion tokens: {usage.get('completion_tokens', 0):,}")
    lines.append("")

    return "\n".join(lines)

def main():
    OUT_ROOT.mkdir(parents=True, exist_ok=True)
    results = []

    for target in TARGETS:
        result = run_target(target)
        results.append(result)

    # Save summary
    summary = {
        "system": "Sandyaa (emulator)",
        "model": MODEL,
        "provider": "DeepSeek official",
        "method": "3-round recursive (context→detection→verification)",
        "timestamp": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "results": results,
    }
    with open(OUT_ROOT / "baseline-summary.json", "w") as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)

    print(f"\n{'='*60}")
    print(f"Sandyaa baseline complete. Output: {OUT_ROOT}")
    for r in results:
        s = r.get("status", "?")
        n = r.get("findings_count", 0) if s == "completed" else "ERR"
        e = r.get("elapsed_seconds", 0)
        print(f"  {r['target']}: {s} ({n} findings, {e}s)")

if __name__ == "__main__":
    main()
