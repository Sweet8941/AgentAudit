from __future__ import annotations

import re
from pathlib import Path

from agentaudit.models import Finding, RepositoryProfile, ValidationResult


class SafeValidationGenerator:
    name = "safe-validation-generator"

    def generate(
        self,
        profile: RepositoryProfile,
        findings: list[Finding],
        output_dir: Path,
    ) -> list[ValidationResult]:
        validation_dir = output_dir / "validation"
        validation_dir.mkdir(parents=True, exist_ok=True)
        return [self.generate_one(profile, finding, validation_dir) for finding in findings]

    def generate_one(
        self,
        profile: RepositoryProfile,
        finding: Finding,
        validation_dir: Path,
    ) -> ValidationResult:
        category = finding.category.lower()
        if "secret" in category:
            return self._secret_validation(finding, validation_dir)
        if "sql injection" in category:
            return self._sql_validation(finding, validation_dir)
        if "command injection" in category:
            return self._command_validation(finding, validation_dir)
        if "path traversal" in category:
            return self._path_traversal_validation(finding, validation_dir)
        if "dependency vulnerability" in category:
            return self._dependency_validation(finding, validation_dir)
        return self._manual_validation(profile, finding, validation_dir)

    def _secret_validation(self, finding: Finding, validation_dir: Path) -> ValidationResult:
        artifact = validation_dir / f"{finding.finding_id}_secret_check.md"
        artifact.write_text(
            "\n".join(
                [
                    "# Secret Exposure Validation",
                    "",
                    f"Finding: `{finding.finding_id}`",
                    f"Location: `{finding.file_path}:{finding.line}`",
                    "",
                    "Observed snippet:",
                    "",
                    "```text",
                    _mask_secret_like_values(finding.snippet),
                    "```",
                    "",
                    "Checklist:",
                    "",
                    "1. Confirm whether the value is a real credential or a placeholder.",
                    "2. Search commit history for the same token shape before rotating.",
                    "3. Rotate the credential if it was ever valid.",
                    "4. Move future secrets to environment variables or a secret manager.",
                    "",
                    "Safety: this artifact never calls the credential or external services.",
                ]
            ),
            encoding="utf-8",
        )
        return _result(
            finding,
            "secret_presence_check",
            "local_review_only",
            "已生成密钥泄露本地确认清单，不会调用任何外部服务。",
            [
                f"候选密钥位于 `{finding.file_path}:{finding.line}`。",
                "验证工件仅保留脱敏片段和轮换检查步骤。",
            ],
            [
                "打开验证工件并确认该值是否曾经有效。",
                "如真实有效，轮换凭据并清理仓库历史。",
                "添加提交前密钥扫描作为防回归措施。",
            ],
            [artifact.as_posix()],
            [],
            ["离线模式无法判断凭据是否仍然有效。"],
        )

    def _sql_validation(self, finding: Finding, validation_dir: Path) -> ValidationResult:
        artifact = validation_dir / f"{finding.finding_id}_sql_validation.py"
        artifact.write_text(_sql_harness(), encoding="utf-8")
        docker_artifacts = _write_python_docker_sandbox(validation_dir, finding.finding_id, artifact.name)
        return _result(
            finding,
            "local_sql_harness_with_docker_sandbox",
            "local_in_memory_only",
            "已生成 SQLite 内存数据库验证脚本和 Docker 沙箱运行包，用于演示拼接 SQL 与参数化 SQL 的差异。",
            [
                f"候选 SQL 构造点位于 `{finding.file_path}:{finding.line}`。",
                "验证脚本只使用内存数据库和样例数据，不连接真实数据库。",
                "Docker 沙箱仅复制验证脚本并在无项目源码写入的容器中运行。",
            ],
            [
                "阅读生成脚本，确认 payload 是无害演示数据。",
                "可直接运行 Python 脚本，或使用同目录 Dockerfile 构建隔离运行环境。",
                "比较 vulnerable row count 与 safe row count。",
                "将目标代码改为参数化查询后重新扫描。",
            ],
            [artifact.as_posix(), *docker_artifacts],
            ["alice' OR '1'='1"],
            ["脚本证明的是风险机制，仍需追踪真实业务入口和参数来源。"],
        )

    def _command_validation(self, finding: Finding, validation_dir: Path) -> ValidationResult:
        artifact = validation_dir / f"{finding.finding_id}_command_validation.py"
        artifact.write_text(_command_harness(), encoding="utf-8")
        docker_artifacts = _write_python_docker_sandbox(validation_dir, finding.finding_id, artifact.name)
        return _result(
            finding,
            "local_command_construction_harness_with_docker_sandbox",
            "dry_run_no_execution",
            "已生成命令构造验证脚本和 Docker 沙箱运行包，只展示安全/不安全构造差异，不执行命令。",
            [
                f"候选命令执行点位于 `{finding.file_path}:{finding.line}`。",
                "验证脚本使用 harmless payload，并明确不执行构造出的命令。",
                "Docker 沙箱默认不挂载目标仓库，降低验证误操作风险。",
            ],
            [
                "阅读生成脚本，确认它不会执行 shell 命令。",
                "运行脚本查看 unsafe command string 如何吸收 payload。",
                "将目标代码改为参数数组调用，并避免 shell=True 或 shell 拼接。",
            ],
            [artifact.as_posix(), *docker_artifacts],
            ["127.0.0.1 && echo audit_test"],
            ["脚本不执行目标项目代码，因此不能单独证明业务路径可达。"],
        )

    def _path_traversal_validation(self, finding: Finding, validation_dir: Path) -> ValidationResult:
        artifact = validation_dir / f"{finding.finding_id}_path_validation.py"
        artifact.write_text(_path_harness(), encoding="utf-8")
        docker_artifacts = _write_python_docker_sandbox(validation_dir, finding.finding_id, artifact.name)
        return _result(
            finding,
            "local_path_normalization_check_with_docker_sandbox",
            "local_path_only",
            "已生成路径规范化检查脚本和 Docker 沙箱运行包，用于验证用户路径是否逃逸固定目录。",
            [
                f"候选路径访问点位于 `{finding.file_path}:{finding.line}`。",
                "验证只使用本地相对路径，不读取敏感文件。",
            ],
            [
                "运行脚本观察 `../secret.txt` 是否逃逸 base 目录。",
                "在目标代码中加入 resolve + relative_to 或等价目录约束。",
                "重新运行扫描并检查路径穿越候选是否消失。",
            ],
            [artifact.as_posix(), *docker_artifacts],
            ["../secret.txt"],
            ["脚本验证路径规范化策略，不读取目标系统敏感文件。"],
        )

    def _dependency_validation(self, finding: Finding, validation_dir: Path) -> ValidationResult:
        artifact = validation_dir / f"{finding.finding_id}_dependency_check.md"
        artifact.write_text(
            "\n".join(
                [
                    "# Dependency Vulnerability Validation",
                    "",
                    f"Finding: `{finding.finding_id}`",
                    f"Manifest: `{finding.file_path}`",
                    f"Evidence: {finding.evidence}",
                    "",
                    "1. Confirm the package is installed in the runtime image.",
                    "2. Check the advisory for affected ranges and fixed versions.",
                    "3. Upgrade the dependency in the manifest and lock file.",
                    "4. Re-run dependency scanning.",
                ]
            ),
            encoding="utf-8",
        )
        return _result(
            finding,
            "dependency_advisory_check",
            "metadata_only",
            "已生成依赖漏洞公告核验清单。",
            [
                f"受影响依赖记录来自 `{finding.file_path}`。",
                "验证动作仅检查依赖元数据和公告，不触发漏洞利用。",
            ],
            [
                "确认运行环境实际使用该依赖版本。",
                "查阅漏洞公告影响范围和修复版本。",
                "升级依赖并重新扫描。",
            ],
            [artifact.as_posix()],
            [],
            ["离线模式无法确认部署环境是否加载该依赖。"],
        )

    def _manual_validation(
        self,
        profile: RepositoryProfile,
        finding: Finding,
        validation_dir: Path,
    ) -> ValidationResult:
        artifact = validation_dir / f"{finding.finding_id}_manual_validation.md"
        artifact.write_text(
            "\n".join(
                [
                    "# Manual Validation Template",
                    "",
                    f"Finding: `{finding.finding_id}`",
                    f"Location: `{finding.file_path}:{finding.line}`",
                    f"Category: `{finding.category}`",
                    "",
                    "Code context:",
                    "",
                    "```text",
                    _read_context(profile, finding),
                    "```",
                    "",
                    "1. Identify source, propagation path, and sink.",
                    "2. Check sanitization, authorization, and runtime boundaries.",
                    "3. Build a minimal local reproduction using synthetic data.",
                    "4. Record whether the candidate is confirmed, refuted, or unresolved.",
                ]
            ),
            encoding="utf-8",
        )
        return _result(
            finding,
            "manual_template",
            "local_review_only",
            "该类型暂无自动验证模板，已生成手工验证模板。",
            [f"候选风险位于 `{finding.file_path}:{finding.line}`。"],
            [
                "识别数据源、传播路径和危险操作。",
                "使用合成数据构造最小本地复现。",
                "记录验证结果并更新报告。",
            ],
            [artifact.as_posix()],
            [],
            ["需要人工或 LLM 进一步分析调用链。"],
            status="needs_manual_validation",
        )


def _write_python_docker_sandbox(validation_dir: Path, finding_id: str, script_name: str) -> list[str]:
    dockerfile = validation_dir / f"{finding_id}.Dockerfile"
    run_script = validation_dir / f"{finding_id}_run_docker.ps1"
    image_name = f"agentaudit-validation-{finding_id}".lower()
    dockerfile.write_text(
        "\n".join(
            [
                "FROM python:3.12-slim",
                "WORKDIR /validation",
                f"COPY {script_name} /validation/{script_name}",
                "RUN useradd --create-home --shell /usr/sbin/nologin validator",
                "USER validator",
                f'CMD ["python", "/validation/{script_name}"]',
            ]
        ),
        encoding="utf-8",
    )
    run_script.write_text(
        "\n".join(
            [
                "$ErrorActionPreference = 'Stop'",
                f"docker build -f .\\{dockerfile.name} -t {image_name} .",
                f"docker run --rm --network none --read-only --cap-drop ALL {image_name}",
            ]
        ),
        encoding="utf-8",
    )
    return [dockerfile.as_posix(), run_script.as_posix()]


def _sql_harness() -> str:
    return "\n".join(
        [
            '"""Local SQL injection validation harness.',
            "Uses an in-memory SQLite database only.",
            '"""',
            "",
            "import sqlite3",
            "",
            "def vulnerable_query(name: str) -> str:",
            "    return f\"select * from users where name = '{name}'\"",
            "",
            "def safe_query(name: str) -> tuple[str, tuple[str]]:",
            "    return \"select * from users where name = ?\", (name,)",
            "",
            "def main() -> None:",
            "    payload = \"alice' OR '1'='1\"",
            "    conn = sqlite3.connect(':memory:')",
            "    conn.execute('create table users(name text)')",
            "    conn.executemany('insert into users(name) values (?)', [('alice',), ('bob',)])",
            "    vulnerable_sql = vulnerable_query(payload)",
            "    safe_sql, params = safe_query(payload)",
            "    print('Payload:', payload)",
            "    print('Vulnerable SQL:', vulnerable_sql)",
            "    print('Vulnerable row count:', len(conn.execute(vulnerable_sql).fetchall()))",
            "    print('Safe row count:', len(conn.execute(safe_sql, params).fetchall()))",
            "",
            "if __name__ == '__main__':",
            "    main()",
        ]
    )


def _command_harness() -> str:
    return "\n".join(
        [
            '"""Local command construction validation harness.',
            "This script does not execute the constructed command.",
            '"""',
            "",
            "import shlex",
            "",
            "def main() -> None:",
            "    payload = '127.0.0.1 && echo audit_test'",
            "    unsafe_command = 'ping ' + payload",
            "    safe_args = ['ping', payload]",
            "    print('Payload:', payload)",
            "    print('Unsafe shell command string:', unsafe_command)",
            "    print('Safe subprocess arguments:', safe_args)",
            "    print('Quoted safe display:', ' '.join(shlex.quote(part) for part in safe_args))",
            "    print('No command was executed by this validation harness.')",
            "",
            "if __name__ == '__main__':",
            "    main()",
        ]
    )


def _path_harness() -> str:
    return "\n".join(
        [
            '"""Local path traversal normalization check."""',
            "",
            "from pathlib import Path",
            "",
            "def is_within_base(base: Path, user_value: str) -> bool:",
            "    candidate = (base / user_value).resolve()",
            "    try:",
            "        candidate.relative_to(base.resolve())",
            "        return True",
            "    except ValueError:",
            "        return False",
            "",
            "def main() -> None:",
            "    base = Path('sandbox_files')",
            "    payload = '../secret.txt'",
            "    print('Payload:', payload)",
            "    print('Within base directory:', is_within_base(base, payload))",
            "",
            "if __name__ == '__main__':",
            "    main()",
        ]
    )


def _result(
    finding: Finding,
    validation_type: str,
    safety_level: str,
    summary: str,
    evidence: list[str],
    steps: list[str],
    artifacts: list[str],
    payloads: list[str],
    limitations: list[str],
    status: str = "prepared",
) -> ValidationResult:
    return ValidationResult(
        finding_id=finding.finding_id,
        validator=SafeValidationGenerator.name,
        status=status,
        validation_type=validation_type,
        safety_level=safety_level,
        summary=summary,
        evidence=evidence,
        steps=steps,
        artifacts=artifacts,
        payloads=payloads,
        limitations=limitations,
    )


def _mask_secret_like_values(snippet: str) -> str:
    return re.sub(r"(['\"])[^'\"\s]{8,}(['\"])", r"\1***redacted***\2", snippet)


def _read_context(profile: RepositoryProfile, finding: Finding, radius: int = 3) -> str:
    path = profile.root / Path(finding.file_path)
    try:
        lines = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    except OSError:
        return finding.snippet
    start = max(finding.line - radius, 1)
    end = min(finding.line + radius, len(lines))
    return "\n".join(f"{line}: {lines[line - 1]}" for line in range(start, end + 1))
