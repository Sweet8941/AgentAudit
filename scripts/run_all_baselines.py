#!/usr/bin/env python3
"""
统一Baseline运行脚本 — 5个参考系统 × Representative-5项目
DeepAudit 通过其官方服务执行。其余四项是早期提示词仿真器，不是官方系统执行器，
默认禁止运行，也不得用于正式 baseline、Precision、Recall 或 F1。

用法:
    python scripts/run_all_baselines.py --systems all --targets all
    python scripts/run_all_baselines.py --systems deepaudit --targets express-master
    python scripts/run_all_baselines.py --systems agentstalker esaa opensecurity sandyaa --targets maccms10-master flask-main
"""

import argparse
import json
import os
import subprocess
import sys
import time
import traceback
from datetime import datetime
from pathlib import Path

# ============================================================
# 配置
# ============================================================

DEEPSEEK_BASE_URL = os.environ.get("DEEPSEEK_BASE_URL", "https://api.deepseek.com").rstrip("/")
DEEPSEEK_URL = f"{DEEPSEEK_BASE_URL}/chat/completions"
DEEPSEEK_KEY = os.environ.get("DEEPSEEK_API_KEY", "")
DEEPSEEK_MODEL = os.environ.get("BASELINE_MODEL", "deepseek-v4-pro")

BASE_DIR = Path(os.environ.get("AGENTAUDIT_BASE", r"E:\Code\semester6\AgentAudit"))
TEST_DIR = BASE_DIR / "test"
OUTPUT_BASE = BASE_DIR / "1" / "AgentAudit" / "experiments" / "results" / "baselines"

# WSL路径映射
WSL_BASE = Path("/mnt/e/Code/semester6/AgentAudit")
WSL_TEST = WSL_BASE / "test"

# Representative-5: 小→大, 覆盖5种语言
REPRESENTATIVE_TARGETS = {
    "express-master":   {"lang": "JavaScript", "size": "small"},
    "flask-main":       {"lang": "Python",     "size": "small"},
    "maccms10-master":  {"lang": "PHP",        "size": "small"},
    "gogs-main":        {"lang": "Go",         "size": "medium"},
    "openvpn-master":   {"lang": "C",          "size": "medium"},
}

SYSTEMS = ["deepaudit", "agentstalker", "esaa", "opensecurity", "sandyaa"]

# ============================================================
# LLM调用
# ============================================================

def call_deepseek(system_prompt: str, user_prompt: str, max_tokens: int = 4096, temperature: float = 0.1) -> str:
    """Call the official DeepSeek OpenAI-compatible endpoint for non-comparable experiments."""
    import requests
    if not DEEPSEEK_KEY:
        raise RuntimeError("DEEPSEEK_API_KEY is not configured.")
    resp = requests.post(
        DEEPSEEK_URL,
        headers={"Authorization": f"Bearer {DEEPSEEK_KEY}", "Content-Type": "application/json"},
        json={
            "model": DEEPSEEK_MODEL,
            "messages": [
                {"role": "system", "content": system_prompt[:8000]},
                {"role": "user", "content": user_prompt[:16000]},
            ],
            "temperature": temperature,
            "max_tokens": max_tokens,
        },
        timeout=480,
    )
    resp.raise_for_status()
    data = resp.json()
    content = data["choices"][0]["message"]["content"]
    usage = data.get("usage", {})
    return content, usage


def truncate_output(text: str, max_len: int = 8000) -> str:
    if len(text) <= max_len:
        return text
    return text[:max_len] + f"\n... [truncated, {len(text)} total chars]"


# ============================================================
# 1. DeepAudit
# ============================================================

def run_deepaudit(target_name: str, target_path: str, output_dir: Path) -> dict:
    """通过DeepAudit HTTP API提交审计任务"""
    import requests

    result = {"system": "deepaudit", "target": target_name, "status": "unknown", "findings": [], "error": None}
    start = time.time()

    try:
        # 1. 登录获取token
        login_resp = requests.post(
            "http://localhost:8000/api/v1/auth/login",
            data={"username": "demo@example.com", "password": "demo123"},
            timeout=10,
        )
        login_resp.raise_for_status()
        token = login_resp.json()["access_token"]
        headers = {"Authorization": f"Bearer {token}"}

        # 2. 创建项目
        # 目标路径需要是容器内可访问的路径
        # DeepAudit容器挂载了宿主目录，检查volumes
        # 先尝试用API创建项目并提交扫描
        project_resp = requests.post(
            "http://localhost:8000/api/v1/projects/",
            headers=headers,
            json={
                "name": f"baseline-{target_name}",
                "description": f"Baseline audit for {target_name}",
                "repo_url": "",
                "local_path": target_path,
            },
            timeout=30,
        )

        if project_resp.status_code in (200, 201):
            project_data = project_resp.json()
            project_id = project_data.get("id")
            result["project_id"] = project_id
        elif project_resp.status_code == 400:
            # 项目可能已存在，尝试列表获取
            list_resp = requests.get("http://localhost:8000/api/v1/projects/", headers=headers, timeout=10)
            projects = list_resp.json() if list_resp.ok else []
            project_id = None
            for p in (projects if isinstance(projects, list) else projects.get("items", [])):
                if target_name in str(p.get("name", "")):
                    project_id = p["id"]
                    break
            if not project_id and projects:
                # 取第一个项目的ID格式参考
                pass
            result["project_id"] = project_id
        else:
            result["error"] = f"Create project failed: {project_resp.status_code} {project_resp.text[:200]}"

        # 3. 提交审计任务
        if result.get("project_id"):
            task_resp = requests.post(
                "http://localhost:8000/api/v1/tasks/",
                headers=headers,
                json={
                    "project_id": result["project_id"],
                    "task_type": "full_audit",
                },
                timeout=30,
            )
            if task_resp.ok:
                task_data = task_resp.json()
                result["task_id"] = task_data.get("id")
                result["status"] = "submitted"
            else:
                result["error"] = f"Submit task failed: {task_resp.status_code} {task_resp.text[:200]}"

        # 如果API路径复杂，退化为直接记录DeepAudit可通过Web界面操作
        result["status"] = result.get("status", "api_interacted")
        result["elapsed_seconds"] = round(time.time() - start, 2)

    except Exception as e:
        result["error"] = str(e)
        result["status"] = "failed"
        result["elapsed_seconds"] = round(time.time() - start, 2)

    return result


# ============================================================
# 2. AgentStalker
# ============================================================

def run_agentstalker(target_name: str, target_path: str, output_dir: Path) -> dict:
    """AgentStalker: 静态分析模块 + LLM决策编排"""
    result = {"system": "agentstalker", "target": target_name, "status": "unknown", "findings": [], "error": None}
    start = time.time()

    stalker_dir = WSL_BASE / "AgentStalker"
    output_dir.mkdir(parents=True, exist_ok=True)

    target_size = REPRESENTATIVE_TARGETS.get(target_name, {}).get("size", "small")
    max_f = 8 if target_size == "small" else 5
    max_chars = 1500 if target_size == "small" else 1000

    try:
        # Stage 1: 静态分析（不需要LLM）
        analyze_output = output_dir / "project_analysis.json"
        try:
            subprocess.run(
                [sys.executable, "-m", "sandbox.analyze", "--source", target_path, "--output", str(analyze_output)],
                cwd=str(stalker_dir),
                capture_output=True, text=True, timeout=120,
            )
        except Exception as e:
            result["stage1_error"] = str(e)

        # 读取分析结果
        analysis_data = {}
        if analyze_output.exists():
            try:
                analysis_data = json.loads(analyze_output.read_text())
            except:
                pass

        # Stage 2: 读SKILL.md关键内容 + 攻击payload
        skill_path = stalker_dir / "SKILL.md"
        skill_content = skill_path.read_text()[:6000] if skill_path.exists() else ""

        # 读攻击模式
        patterns_path = stalker_dir / "core" / "agent_patterns.yaml"
        patterns_content = patterns_path.read_text()[:4000] if patterns_path.exists() else ""

        # Stage 3: LLM决策 — 基于分析结果发现漏洞
        system_prompt = f"""你是AgentStalker安全审计系统的LLM决策层。你的任务是基于静态分析结果发现安全漏洞。

AgentStalker攻击模式参考:
{patterns_content}

关键审计规则:
{skill_content}"""

        # 收集目标代码片段（限制量避免LLM超时）
        code_snippets = _collect_code_snippets(target_path, max_files=max_f, max_chars_per_file=max_chars)

        user_prompt = f"""对以下项目进行安全审计:

项目: {target_name}
语言: {REPRESENTATIVE_TARGETS.get(target_name, {}).get('lang', 'unknown')}
静态分析结果: {truncate_output(json.dumps(analysis_data, ensure_ascii=False, indent=2), 4000)}

关键代码文件:
{code_snippets}

请列出所有发现的安全漏洞，每个漏洞包含:
1. 漏洞类型 (CWE编号)
2. 严重等级 (Critical/High/Medium/Low)
3. 文件路径和行号
4. 完整的攻击路径描述 (Source → Sink)
5. 是否存在防护措施

输出JSON格式:
{{
  "vulnerabilities": [
    {{
      "cwe": "CWE-89",
      "severity": "High",
      "file": "path/to/file",
      "line": 42,
      "title": "SQL注入",
      "description": "...",
      "attack_path": "用户输入 → 参数拼接 → SQL查询",
      "has_guard": false
    }}
  ]
}}"""

        llm_response, usage = call_deepseek(system_prompt, user_prompt, max_tokens=4096)
        result["llm_usage"] = usage
        result["llm_response_raw"] = truncate_output(llm_response, 6000)

        # 尝试解析JSON
        parsed = _extract_json(llm_response)
        if parsed and "vulnerabilities" in parsed:
            result["findings"] = parsed["vulnerabilities"]
            result["status"] = "completed"
        else:
            result["findings"] = [{"raw_response": truncate_output(llm_response, 3000)}]
            result["status"] = "completed_partial"

        result["analysis_data"] = truncate_output(json.dumps(analysis_data, ensure_ascii=False), 3000)
        result["elapsed_seconds"] = round(time.time() - start, 2)

    except Exception as e:
        result["error"] = str(e)
        result["status"] = "failed"
        result["elapsed_seconds"] = round(time.time() - start, 2)

    return result


# ============================================================
# 3. ESAA-Security
# ============================================================

def run_esaa(target_name: str, target_path: str, output_dir: Path) -> dict:
    """ESAA-Security: 读取playbook + LLM逐项执行检查"""
    result = {"system": "esaa-security", "target": target_name, "status": "unknown", "findings": [], "error": None}
    start = time.time()

    esaa_dir = WSL_BASE / "ESAAsecurity"
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        # 读取playbook和roadmap
        playbook_path = esaa_dir / ".roadmap" / "playbooks.security.json"
        roadmap_path = esaa_dir / ".roadmap" / "roadmap.security.json"

        playbook = json.loads(playbook_path.read_text()) if playbook_path.exists() else {}
        roadmap = json.loads(roadmap_path.read_text()) if roadmap_path.exists() else {}

        # 提取检查项
        checks = []
        if isinstance(playbook, dict):
            for domain, domain_checks in playbook.items():
                if isinstance(domain_checks, list):
                    for check in domain_checks[:3]:  # 每域最多3项控制成本
                        checks.append(check)
                elif isinstance(domain_checks, dict):
                    for check_id, check_data in list(domain_checks.items())[:3]:
                        checks.append({"id": check_id, **check_data} if isinstance(check_data, dict) else {"id": check_id, "data": check_data})

        # 读取precision_guidance
        security_audit_path = esaa_dir / "src" / "esaa" / "security_audit.py"
        precision_content = security_audit_path.read_text()[:3000] if security_audit_path.exists() else ""

        # 收集代码
        code_snippets = _collect_code_snippets(target_path, max_files=8, max_chars_per_file=1500)

        # 批量执行检查（一次LLM调用处理多个check，控制成本）
        checks_desc = json.dumps(checks[:30], ensure_ascii=False, indent=2)[:6000]  # 限制30个check

        system_prompt = f"""你是ESAA-Security事件溯源审计系统的LLM执行层。
你需要按照playbook中的检查项逐项审计目标项目，输出每个检查项的结果。

精确性策略:
{precision_content}"""

        user_prompt = f"""对以下项目执行安全审计检查:

项目: {target_name}
语言: {REPRESENTATIVE_TARGETS.get(target_name, {}).get('lang', 'unknown')}

检查项列表:
{checks_desc}

项目关键代码:
{code_snippets}

对每个检查项，输出:
- check_id
- status: pass / fail / needs_manual_review
- evidence: 具体的代码证据
- severity: Critical / High / Medium / Low / Info

输出JSON格式:
{{
  "checks_performed": <数量>,
  "checks_passed": <数量>,
  "checks_failed": <数量>,
  "findings": [
    {{
      "check_id": "...",
      "status": "fail",
      "severity": "High",
      "title": "...",
      "evidence": "文件xxx行yyy存在...",
      "recommendation": "..."
    }}
  ]
}}"""

        llm_response, usage = call_deepseek(system_prompt, user_prompt, max_tokens=4096)
        result["llm_usage"] = usage
        result["checks_count"] = len(checks)

        parsed = _extract_json(llm_response)
        if parsed and "findings" in parsed:
            result["findings"] = parsed["findings"]
            result["checks_performed"] = parsed.get("checks_performed", len(checks))
            result["checks_passed"] = parsed.get("checks_passed", 0)
            result["checks_failed"] = parsed.get("checks_failed", 0)
            result["status"] = "completed"
        else:
            result["findings"] = [{"raw_response": truncate_output(llm_response, 3000)}]
            result["status"] = "completed_partial"

        result["elapsed_seconds"] = round(time.time() - start, 2)

    except Exception as e:
        result["error"] = str(e)
        result["status"] = "failed"
        result["elapsed_seconds"] = round(time.time() - start, 2)

    return result


# ============================================================
# 4. OpenSecurity
# ============================================================

def run_opensecurity(target_name: str, target_path: str, output_dir: Path) -> dict:
    """OpenSecurity: 提取Agent prompt + LLM运行"""
    result = {"system": "opensecurity", "target": target_name, "status": "unknown", "findings": [], "error": None}
    start = time.time()

    opensec_dir = WSL_BASE / "OpenSecurity"
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        # 读取web-analysis agent（最相关）
        agents_dir = opensec_dir / ".opencode" / "agents"
        rules_dir = opensec_dir / ".opencode" / "agents-rules"

        agent_prompt = ""
        web_agent_path = agents_dir / "web-analysis.md"
        if web_agent_path.exists():
            agent_prompt = web_agent_path.read_text()[:8000]
        else:
            # fallback: security-coordinator
            coord_path = agents_dir / "security-coordinator.md"
            if coord_path.exists():
                agent_prompt = coord_path.read_text()[:8000]

        # 读取共享规则
        shared_rules = ""
        if rules_dir.exists():
            for rule_file in sorted(rules_dir.glob("*.md"))[:3]:
                shared_rules += rule_file.read_text()[:2000] + "\n\n"

        # 读取工具脚本清单
        shell_dir = opensec_dir / "shell" / "library"
        tools_list = ""
        if shell_dir.exists():
            tools_list = "\n".join(f.name for f in shell_dir.glob("*.sh")[:20])

        # 收集代码
        code_snippets = _collect_code_snippets(target_path, max_files=8, max_chars_per_file=1500)

        system_prompt = f"""你是OpenSecurity多领域安全分析平台的Web安全分析Agent。

Agent指令:
{agent_prompt}

共享规则:
{shared_rules}

可用工具:
{tools_list}"""

        user_prompt = f"""对以下项目执行Web安全审计:

项目: {target_name}
语言: {REPRESENTATIVE_TARGETS.get(target_name, {}).get('lang', 'unknown')}

关键代码文件:
{code_snippets}

请识别所有安全漏洞，对每个漏洞输出:
1. 漏洞类型和CWE编号
2. 严重等级
3. 文件路径和行号
4. 攻击向量描述
5. 修复建议

输出JSON:
{{
  "findings": [
    {{
      "cwe": "CWE-79",
      "severity": "Medium",
      "title": "跨站脚本(XSS)",
      "file": "path/to/file",
      "line": 42,
      "description": "...",
      "attack_vector": "...",
      "remediation": "..."
    }}
  ],
  "summary": {{
    "total": 0,
    "critical": 0,
    "high": 0,
    "medium": 0,
    "low": 0
  }}
}}"""

        llm_response, usage = call_deepseek(system_prompt, user_prompt, max_tokens=4096)
        result["llm_usage"] = usage

        parsed = _extract_json(llm_response)
        if parsed and "findings" in parsed:
            result["findings"] = parsed["findings"]
            result["summary"] = parsed.get("summary", {})
            result["status"] = "completed"
        else:
            result["findings"] = [{"raw_response": truncate_output(llm_response, 3000)}]
            result["status"] = "completed_partial"

        result["elapsed_seconds"] = round(time.time() - start, 2)

    except Exception as e:
        result["error"] = str(e)
        result["status"] = "failed"
        result["elapsed_seconds"] = round(time.time() - start, 2)

    return result


# ============================================================
# 5. Sandyaa
# ============================================================

def run_sandyaa(target_name: str, target_path: str, output_dir: Path) -> dict:
    """Sandyaa: Python替代执行器，模拟RLM递归分析"""
    result = {"system": "sandyaa", "target": target_name, "status": "unknown", "findings": [], "error": None}
    start = time.time()

    sandyaa_dir = WSL_BASE / "Sandyaa"
    output_dir.mkdir(parents=True, exist_ok=True)

    try:
        # 读取Sandyaa的prompt模板（从源码提取关键检测prompt）
        detector_path = sandyaa_dir / "src" / "detector" / "vulnerability-detector.ts"
        detector_content = detector_path.read_text()[:4000] if detector_path.exists() else ""

        # 读取语言模式
        lang_patterns_path = sandyaa_dir / "src" / "detector" / "language-patterns.ts"
        lang_patterns = lang_patterns_path.read_text()[:3000] if lang_patterns_path.exists() else ""

        # 收集代码
        code_snippets = _collect_code_snippets(target_path, max_files=8, max_chars_per_file=1500)

        # Round 1: Context Building
        context_prompt = f"""分析以下代码项目的安全上下文:

项目: {target_name}
语言: {REPRESENTATIVE_TARGETS.get(target_name, {}).get('lang', 'unknown')}

代码:
{code_snippets}

输出:
1. 入口点列表
2. 信任边界
3. 敏感sink列表
4. 数据流概要

JSON格式:
{{"entry_points": [...], "trust_boundaries": [...], "sensitive_sinks": [...], "data_flows": [...]}}"""

        context_response, usage1 = call_deepseek(
            "你是Sandyaa安全审计系统的上下文构建模块。", context_prompt, max_tokens=3000)

        # Round 2: Vulnerability Detection (核心)
        detection_prompt = f"""基于以下项目上下文，发现安全漏洞:

项目: {target_name}
代码:
{code_snippets[:12000]}

上下文分析:
{truncate_output(context_response, 3000)}

已知漏洞模式:
{lang_patterns}

⚠️ 关键要求:
- 只报告有具体代码证据的漏洞
- 必须给出文件路径和行号
- 必须描述完整攻击路径

输出JSON:
{{
  "vulnerabilities": [
    {{
      "cwe": "CWE-89",
      "severity": "High",
      "title": "...",
      "file": "...",
      "line": 0,
      "description": "...",
      "attack_path": "source → ... → sink",
      "confidence": 0.9,
      "poc_outline": "如何验证此漏洞"
    }}
  ]
}}"""

        detection_response, usage2 = call_deepseek(
            "你是Sandyaa安全审计系统的漏洞检测模块。你的任务是发现真实可利用的安全漏洞，拒绝假阳性。",
            detection_prompt, max_tokens=4096)

        # Round 3: Verification (简化的递归验证)
        vulns_parsed = _extract_json(detection_response)
        vulns_list = vulns_parsed.get("vulnerabilities", []) if vulns_parsed else []

        if vulns_list:
            verify_prompt = f"""验证以下漏洞是否为真阳性:

{json.dumps(vulns_list[:5], ensure_ascii=False, indent=2)}

对每个漏洞判断:
1. 攻击路径是否完整可达？
2. 是否存在被忽略的防护措施？
3. 是否在测试/示例代码中？

输出JSON:
{{
  "verified_vulnerabilities": [
    {{
      "original_index": 0,
      "verdict": "confirmed" | "false_positive" | "needs_review",
      "confidence": 0.0-1.0,
      "reasoning": "..."
    }}
  ]
}}"""

            verify_response, usage3 = call_deepseek(
                "你是Sandyaa安全审计系统的验证模块。你负责过滤误报。",
                verify_prompt, max_tokens=3000)

            verified = _extract_json(verify_response)
            if verified and "verified_vulnerabilities" in verified:
                for vv in verified["verified_vulnerabilities"]:
                    idx = vv.get("original_index", 0)
                    if idx < len(vulns_list):
                        vulns_list[idx]["verdict"] = vv.get("verdict", "needs_review")
                        vulns_list[idx]["verification_confidence"] = vv.get("confidence", 0.5)

            result["llm_usage"] = {"round1_context": usage1, "round2_detection": usage2, "round3_verification": usage3}
        else:
            result["llm_usage"] = {"round1_context": usage1, "round2_detection": usage2}

        result["findings"] = vulns_list
        result["context_analysis"] = truncate_output(context_response, 2000)
        result["status"] = "completed"
        result["elapsed_seconds"] = round(time.time() - start, 2)

    except Exception as e:
        result["error"] = str(e)
        result["status"] = "failed"
        result["elapsed_seconds"] = round(time.time() - start, 2)

    return result


# ============================================================
# 工具函数
# ============================================================

def _collect_code_snippets(target_path: str, max_files: int = 15, max_chars_per_file: int = 3000) -> str:
    """收集目标项目的关键代码片段 — 使用find+os.walk避免rglob在挂载盘上的性能问题"""
    target = Path(target_path)
    if not target.exists():
        return f"(路径不存在: {target_path})"

    security_keywords = ['auth', 'login', 'session', 'token', 'crypto', 'password',
                         'secret', 'admin', 'route', 'api', 'middleware', 'handler',
                         'config', 'setting', 'db', 'sql', 'exec', 'eval', 'upload',
                         'command', 'shell', 'process', 'subprocess']

    ext_set = {'.py', '.js', '.ts', '.php', '.go', '.java', '.c', '.cpp', '.h', '.rb'}
    skip_dirs = {'test', 'tests', '__pycache__', 'node_modules', 'vendor',
                 'example', 'examples', 'docs', 'doc', '.git', 'dist', 'build'}

    files = []
    for root, dirs, fnames in os.walk(target):
        dirs[:] = [d for d in dirs if d not in skip_dirs]
        for fname in fnames:
            if any(fname.endswith(ext) for ext in ext_set):
                files.append(os.path.join(root, fname))
        if len(files) > max_files * 5:
            break

    def security_score(f):
        name_lower = f.lower()
        return sum(1 for kw in security_keywords if kw in name_lower)

    files.sort(key=security_score, reverse=True)
    files = files[:max_files]

    snippets = []
    total_chars = 0
    for fpath in files:
        try:
            with open(fpath, 'r', errors='ignore') as f:
                content = f.read()
            if len(content) > max_chars_per_file:
                content = content[:max_chars_per_file] + "\n... [truncated]"
            rel_path = os.path.relpath(fpath, str(target))
            snippets.append(f"### {rel_path}\n```\n{content}\n```")
            total_chars += len(content)
            if total_chars > 40000:
                break
        except:
            continue

    return "\n\n".join(snippets)


def _extract_json(text: str) -> dict | None:
    """从LLM响应中提取JSON"""
    import re

    # 1. markdown代码块
    match = re.search(r'```(?:json)?\s*\n([\s\S]*?)\n```', text)
    if match:
        try:
            return json.loads(match.group(1))
        except:
            pass

    # 2. 找最外层{...}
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
                    return json.loads(text[start:i + 1])
                except:
                    start = -1

    # 3. 整体尝试
    try:
        return json.loads(text)
    except:
        return None


# ============================================================
# 主函数
# ============================================================

def main():
    parser = argparse.ArgumentParser(description="统一Baseline运行脚本")
    parser.add_argument("--systems", nargs="+", default=["all"],
                        choices=["all"] + SYSTEMS,
                        help="要运行的系统")
    parser.add_argument("--targets", nargs="+", default=["all"],
                        help="目标项目名称 (all=representative-5)")
    parser.add_argument("--model", default=DEEPSEEK_MODEL,
                        help="DeepSeek模型名")
    parser.add_argument("--output", default=str(OUTPUT_BASE),
                        help="输出目录")
    parser.add_argument(
        "--allow-noncomparable-emulation",
        action="store_true",
        help=(
            "Allow the legacy prompt emulators for AgentStalker/ESAA/OpenSecurity/Sandyaa. "
            "Their output is not an official baseline execution and must not be used for comparison."
        ),
    )
    args = parser.parse_args()

    # 确定系统和目标
    systems = SYSTEMS if "all" in args.systems else args.systems
    targets = list(REPRESENTATIVE_TARGETS.keys()) if "all" in args.targets else args.targets
    emulated_systems = sorted(set(systems) - {"deepaudit"})
    if emulated_systems and not args.allow_noncomparable_emulation:
        parser.error(
            "The selected legacy adapters are prompt emulations, not an official baseline execution: "
            + ", ".join(emulated_systems)
            + ". Install and run the official systems instead. "
            "Use --allow-noncomparable-emulation only for clearly labelled exploratory output."
        )

    output_dir = Path(args.output)
    run_id = datetime.now().strftime("%Y%m%d-%H%M%S")
    run_dir = output_dir / run_id
    run_dir.mkdir(parents=True, exist_ok=True)

    print(f"=== Baseline运行 ===")
    print(f"系统: {systems}")
    print(f"目标: {targets}")
    print(f"模型: {args.model}")
    print(f"输出: {run_dir}")
    print(f"时间: {run_id}")
    print()

    all_results = []
    total = len(systems) * len(targets)
    current = 0

    for system_name in systems:
        system_fn = {
            "deepaudit": run_deepaudit,
            "agentstalker": run_agentstalker,
            "esaa": run_esaa,
            "opensecurity": run_opensecurity,
            "sandyaa": run_sandyaa,
        }[system_name]

        for target_name in targets:
            current += 1
            target_info = REPRESENTATIVE_TARGETS.get(target_name, {"lang": "unknown", "size": "unknown"})

            # 确定目标路径 (Windows + WSL双路径)
            win_path = str(TEST_DIR / target_name)
            wsl_path = str(WSL_TEST / target_name)

            # 选择存在的路径
            if Path(wsl_path).exists():
                actual_path = wsl_path
            elif Path(win_path).exists():
                actual_path = win_path
            else:
                print(f"[{current}/{total}] SKIP {system_name} × {target_name}: path not found")
                continue

            target_output = run_dir / system_name / target_name
            print(f"[{current}/{total}] {system_name} × {target_name} ({target_info['lang']}, {target_info['size']}) ...", end=" ", flush=True)

            try:
                result = system_fn(target_name, actual_path, target_output)
                status_emoji = "✅" if result["status"] == "completed" else "⚠️" if "partial" in result.get("status", "") else "❌"
                n_findings = len(result.get("findings", []))
                elapsed = result.get("elapsed_seconds", 0)
                print(f"{status_emoji} {result['status']} ({n_findings} findings, {elapsed}s)")
            except Exception as e:
                result = {"system": system_name, "target": target_name, "status": "error", "error": str(e)}
                print(f"❌ error: {e}")

            all_results.append(result)

            # 保存单项目结果
            target_output.mkdir(parents=True, exist_ok=True)
            (target_output / "result.json").write_text(
                json.dumps(result, ensure_ascii=False, indent=2, default=str))

    # 保存汇总报告
    summary = {
        "run_id": run_id,
        "model": args.model,
        "systems": systems,
        "targets": targets,
        "total_runs": len(all_results),
        "timestamp": datetime.now().isoformat(),
        "results_summary": [],
        "detailed_results": all_results,
    }

    for r in all_results:
        summary["results_summary"].append({
            "system": r.get("system"),
            "target": r.get("target"),
            "status": r.get("status"),
            "findings_count": len(r.get("findings", [])),
            "elapsed_seconds": r.get("elapsed_seconds"),
            "error": r.get("error"),
        })

    (run_dir / "baseline-report.json").write_text(
        json.dumps(summary, ensure_ascii=False, indent=2, default=str))

    # 打印汇总
    print(f"\n{'='*60}")
    print(f"Baseline运行完成: {len(all_results)}/{total}")
    print(f"{'='*60}")
    print(f"{'系统':<16} {'目标':<20} {'状态':<10} {'发现数':<8} {'耗时':<8}")
    print(f"{'-'*16} {'-'*20} {'-'*10} {'-'*8} {'-'*8}")
    for r in all_results:
        print(f"{r.get('system','?'):<16} {r.get('target','?'):<20} {r.get('status','?'):<10} "
              f"{len(r.get('findings',[])):<8} {r.get('elapsed_seconds',0):.1f}s")

    print(f"\n报告: {run_dir / 'baseline-report.json'}")


if __name__ == "__main__":
    main()
