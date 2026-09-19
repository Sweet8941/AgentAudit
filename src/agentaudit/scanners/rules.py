from __future__ import annotations

import hashlib
import re
from dataclasses import dataclass

from agentaudit.models import Finding, RepositoryProfile, ScannerResult, SourceFile


@dataclass(frozen=True)
class Rule:
    rule_id: str
    title: str
    category: str
    severity: str
    confidence: str
    pattern: re.Pattern[str]
    recommendation: str
    languages: set[str] | None = None

    def applies_to(self, source_file: SourceFile) -> bool:
        return self.languages is None or source_file.language in self.languages


class RuleBasedScanner:
    name = "rule-based-scanner"

    def __init__(self, rules: list[Rule] | None = None) -> None:
        self.rules = rules or DEFAULT_RULES

    def scan(self, profile: RepositoryProfile) -> ScannerResult:
        findings: list[Finding] = []
        for source_file in profile.source_files:
            findings.extend(self._scan_file(source_file))
        findings = sorted(findings, key=lambda item: (item.severity, item.file_path, item.line))
        return ScannerResult(
            name=self.name,
            status="completed",
            message=f"Rule scanner completed with {len(findings)} finding(s).",
            findings=findings,
        )

    def _scan_file(self, source_file: SourceFile) -> list[Finding]:
        try:
            text = source_file.path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            return []

        findings: list[Finding] = []
        for line_number, line in enumerate(text.splitlines(), start=1):
            for rule in self.rules:
                if not rule.applies_to(source_file):
                    continue
                if (
                    rule.rule_id not in {"hardcoded-secret-generic", "aws-access-key", "private-key-material"}
                    and _comment_only(line.strip(), source_file.language)
                ):
                    continue
                if not rule.pattern.search(line):
                    continue
                findings.append(
                    Finding(
                        finding_id=_finding_id(rule.rule_id, source_file.relative_path, line_number),
                        title=rule.title,
                        category=rule.category,
                        severity=rule.severity,
                        confidence=rule.confidence,
                        file_path=source_file.relative_path,
                        line=line_number,
                        snippet=line.strip(),
                        evidence=f"规则 `{rule.rule_id}` 命中了高风险代码模式。",
                        recommendation=rule.recommendation,
                        scanner=self.name,
                        metadata={"rule_id": rule.rule_id, "language": source_file.language},
                    )
                )
        return findings


def _finding_id(rule_id: str, relative_path: str, line_number: int) -> str:
    raw = f"{rule_id}:{relative_path}:{line_number}".encode("utf-8")
    return hashlib.sha1(raw).hexdigest()[:12]


def _comment_only(line: str, language: str) -> bool:
    if not line:
        return True
    if line.startswith(("//", "/*", "*", "<!--")):
        return True
    return language in {"Python", "Ruby", "Shell"} and line.startswith("#")


DEFAULT_RULES = [
    Rule(
        rule_id="hardcoded-secret-generic",
        title="疑似硬编码密钥或口令",
        category="Secret Exposure",
        severity="High",
        confidence="Medium",
        pattern=re.compile(
            r"""(?ix)
            \b(api[_-]?key|secret|token|password|passwd|access[_-]?key)\b
            \s*[:=]\s*
            ['\"][^'\"\s]{8,}['\"]
            """
        ),
        recommendation="将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。",
    ),
    Rule(
        rule_id="aws-access-key",
        title="疑似 AWS Access Key",
        category="Secret Exposure",
        severity="Critical",
        confidence="High",
        pattern=re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
        recommendation="立即吊销该 Access Key，排查访问日志，并改用最小权限的临时凭据。",
    ),
    Rule(
        rule_id="private-key-material",
        title="疑似私钥材料",
        category="Secret Exposure",
        severity="Critical",
        confidence="High",
        pattern=re.compile(r"-----BEGIN (RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----"),
        recommendation="删除仓库中的私钥，轮换对应证书或密钥，并加入提交前密钥扫描。",
    ),
    Rule(
        rule_id="python-command-injection",
        title="Python 命令执行参数可能可控",
        category="Command Injection",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(
            r"""(?x)
            \b(os\.system|os\.popen|subprocess\.(run|call|Popen|check_output))
            \s*\(
            .*?(\+|%|\.format\(|f['\"])
            """
        ),
        recommendation="避免拼接 shell 命令，使用参数数组传参，并对用户输入做白名单校验。",
    ),
    Rule(
        rule_id="php-command-injection",
        title="PHP 命令执行函数可能接收外部输入",
        category="Command Injection",
        severity="High",
        confidence="Medium",
        languages={"PHP"},
        pattern=re.compile(r"\b(system|shell_exec|passthru|exec|popen)\s*\(.*\$_(GET|POST|REQUEST|COOKIE)"),
        recommendation="避免将请求参数传入命令执行函数；必要时使用白名单和 escapeshellarg。",
    ),
    Rule(
        rule_id="python-sql-string-formatting",
        title="SQL 查询疑似通过字符串拼接构造",
        category="SQL Injection",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(
            r"""(?ix)
            \b(execute|executemany|raw)\s*\(
            .*?
            (
                f['\"].*\b(select|insert|update|delete)\b.*\{
                |
                ['\"].*\b(select|insert|update|delete)\b.*(\+|%|\.format\()
            )
            """
        ),
        recommendation="使用参数化查询或 ORM 查询构造器，不要拼接 SQL 字符串。",
    ),
    Rule(
        rule_id="php-sql-request-concat",
        title="PHP SQL 查询疑似拼接请求参数",
        category="SQL Injection",
        severity="High",
        confidence="Medium",
        languages={"PHP"},
        pattern=re.compile(r"\b(mysql_query|mysqli_query|query)\s*\(.*\$_(GET|POST|REQUEST|COOKIE)"),
        recommendation="使用预编译语句和绑定参数，避免直接拼接请求参数。",
    ),
    Rule(
        rule_id="path-traversal-user-input",
        title="文件路径可能由外部输入控制",
        category="Path Traversal",
        severity="Medium",
        confidence="Low",
        pattern=re.compile(r"\b(open|readFile|readFileSync|fopen)\s*\(.*(request\.|params|query|\$_GET|\$_POST)"),
        recommendation="将用户输入限制在固定目录内，规范化路径并拒绝 `..` 等路径穿越片段。",
    ),
    Rule(
        rule_id="dangerous-eval",
        title="发现危险动态执行函数",
        category="Unsafe Evaluation",
        severity="High",
        confidence="Medium",
        languages={"Python", "PHP", "JavaScript", "TypeScript"},
        pattern=re.compile(r"(?<!\.)\b(eval|exec)\s*\("),
        recommendation="移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。",
    ),
    Rule(
        rule_id="xss-innerhtml",
        title="用户输入可能注入 HTML 上下文",
        category="XSS",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\.(innerHTML|outerHTML)\s*=.*(request\.|params|query|\$_GET|\$_POST|document\.write)"),
        recommendation="使用 textContent 或安全模板引擎渲染用户输入，禁止 innerHTML 直接赋值。",
    ),
    Rule(
        rule_id="xss-document-write",
        title="document.write 可能注入脚本",
        category="XSS",
        severity="High",
        confidence="Low",
        pattern=re.compile(r"\bdocument\.write\s*\(.*(request\.|params|query)"),
        recommendation="避免 document.write，使用 DOM API 或框架模板安全渲染。",
    ),
    Rule(
        rule_id="ssrf-url-fetch",
        title="服务端请求 URL 可能由外部输入控制",
        category="SSRF",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\b(requests\.(get|post|put|delete)|urllib\.request\.urlopen|fetch|axios|http\.get)\s*\(.*(request\.|params|query|\$_GET|\$_POST)"),
        recommendation="对请求 URL 做白名单校验，禁止访问内网地址和云元数据服务。",
    ),
    Rule(
        rule_id="rce-runtime-exec",
        title="Java Runtime.exec 可能接收外部输入",
        category="RCE",
        severity="Critical",
        confidence="Medium",
        languages={"Java"},
        pattern=re.compile(r"\bRuntime\.getRuntime\(\)\.exec\s*\("),
        recommendation="避免 Runtime.exec 处理用户输入，使用 ProcessBuilder 并严格校验参数。",
    ),
    Rule(
        rule_id="csrf-missing-token",
        title="表单提交可能缺少 CSRF 保护",
        category="CSRF",
        severity="Medium",
        confidence="Low",
        pattern=re.compile(r"<form[^>]*(method\s*=\s*['\"]post['\"])[^>]*>(?!.*csrf)", re.IGNORECASE),
        recommendation="为所有状态变更表单添加 CSRF Token，并设置 SameSite Cookie 属性。",
    ),
    Rule(
        rule_id="ssti-template-injection",
        title="模板引擎可能注入用户输入",
        category="SSTI",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\b(render_template_string|Template\(|Jinja2\s*\(|Environment\s*\().*\+"),
        recommendation="使用固定模板文件渲染，避免从用户输入构造模板字符串。",
    ),
    Rule(
        rule_id="xxe-xml-parser",
        title="XML 解析可能允许外部实体",
        category="XXE",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\b(xml\.etree\.ElementTree\.parse|lxml\.etree\.parse|DocumentBuilderFactory|SAXParser)\s*\("),
        recommendation="禁用外部实体解析：Python 用 defusedxml，Java 设置 FEATURE_SECURE_PROCESSING。",
    ),
    Rule(
        rule_id="insecure-deserialization",
        title="不安全反序列化可能触发代码执行",
        category="Insecure Deserialization",
        severity="Critical",
        confidence="Medium",
        pattern=re.compile(r"\b(pickle\.loads?|yaml\.load\s*\(|ObjectInputStream|unserialize)\s*\("),
        recommendation="使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。",
    ),
    Rule(
        rule_id="weak-cryptography",
        title="使用弱加密算法或不安全哈希",
        category="Weak Cryptography",
        severity="Medium",
        confidence="Medium",
        pattern=re.compile(
            r"(?:\b(?:MD5|SHA1|md5|sha1|DES|RC4|ECB)\s*\(|"
            r"\bhashlib\.(?:md5|sha1)\s*\(|[\"']crypto/(?:md5|sha1)[\"'])"
        ),
        recommendation="使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。",
    ),
    Rule(
        rule_id="insecure-random",
        title="安全场景使用不安全随机数生成器",
        category="Insecure Random",
        severity="Medium",
        confidence="Medium",
        pattern=re.compile(r"\b(random\.random|random\.randint|Math\.random|mt_rand|rand\s*\()\b"),
        recommendation="安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。",
    ),
    Rule(
        rule_id="auth-bypass-hardcoded",
        title="硬编码认证凭据或弱比较",
        category="Authentication Bypass",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\b(if\s*\(.*==\s*['\"](?:admin|root|password|secret)['\"]|password\s*==\s*['\"])"),
        recommendation="凭据必须从安全存储读取，使用常量时间比较函数防止时序攻击。",
    ),
    Rule(
        rule_id="sensitive-data-exposure-log",
        title="敏感数据可能写入日志或错误响应",
        category="Sensitive Data Exposure",
        severity="Medium",
        confidence="Low",
        pattern=re.compile(r"\b(log|logger|print|console\.log|error)\s*\(.*(password|token|secret|api_key|credit_card)"),
        recommendation="脱敏后再记录日志，禁止将密钥、Token、卡号等写入日志或错误响应。",
    ),
    Rule(
        rule_id="dangerous-config-debug",
        title="Debug 模式或宽松 CORS 配置",
        category="Dangerous Configuration",
        severity="Medium",
        confidence="Medium",
        pattern=re.compile(r"(DEBUG\s*=\s*True|debug\s*:\s*true|CORS_ORIGIN_ALLOW_ALL\s*=\s*True|Access-Control-Allow-Origin\s*:\s*\*)", re.IGNORECASE),
        recommendation="生产环境关闭 Debug，限制 CORS 为具体域名，禁止 Allow-Origin: *。",
    ),
    Rule(
        rule_id="file-upload-no-validation",
        title="文件上传可能缺少类型和大小校验",
        category="File Upload",
        severity="High",
        confidence="Low",
        pattern=re.compile(r"\b(upload|save|write).*file.*(request\.|params|\$_FILES|\$_POST)"),
        recommendation="校验文件类型（白名单扩展名+MIME）、限制大小、存储到非 Web 可达目录。",
    ),
    Rule(
        rule_id="jwt-weak-secret",
        title="JWT 可能使用弱密钥或 none 算法",
        category="JWT Misconfiguration",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\bjwt\.(encode|decode|sign|verify)\s*\([^)]*(secret|password|none|HS256)", re.IGNORECASE),
        recommendation="使用 RS256 等非对称算法，密钥长度 ≥256 位，禁止 none 算法，校验 issuer/audience。",
    ),
    Rule(
        rule_id="buffer-overflow-c-unsafe",
        title="C/C++ 不安全内存操作函数",
        category="Buffer Overflow",
        severity="High",
        confidence="Medium",
        languages={"C", "C/C++"},
        pattern=re.compile(r"\b(strcpy|strcat|sprintf|gets|scanf\s*\([^,]*%s)|vsprintf\b"),
        recommendation="使用 strncpy/snprintf/fgets 等安全替代，或启用编译器栈保护 (-fstack-protector)。",
    ),
    Rule(
        rule_id="integer-overflow",
        title="整数运算可能溢出",
        category="Integer Overflow",
        severity="Medium",
        confidence="Low",
        languages={"C", "C/C++", "Java"},
        pattern=re.compile(r"\b(int|long|size_t|unsigned)\s+\w+\s*[=;].*\*\s*\w+|\bmalloc\s*\(\s*\w+\s*\*\s*\w+\s*\)"),
        recommendation="乘法分配前检查溢出：用 __builtin_mul_overflow (GCC) 或 SafeInt (C++)。",
    ),
    Rule(
        rule_id="open-redirect",
        title="重定向 URL 可能由外部输入控制",
        category="Open Redirect",
        severity="Medium",
        confidence="Medium",
        pattern=re.compile(r"\b(redirect|sendRedirect|header\s*\(\s*['\"]Location)['\"].*(request\.|params|query|\$_GET|\$_POST)"),
        recommendation="校验重定向目标为白名单域名或相对路径，拒绝外部 URL。",
    ),
    Rule(
        rule_id="ldap-injection",
        title="LDAP 查询可能拼接用户输入",
        category="LDAP Injection",
        severity="High",
        confidence="Medium",
        pattern=re.compile(r"\b(ldap_search|ldap_bind|LdapContext)\s*\(.*(request\.|params|query|\$_GET|\$_POST)"),
        recommendation="使用参数化 LDAP 查询，对用户输入转义特殊字符 (*()\\)。",
    ),
    Rule(
        rule_id="dependency-vulnerability-known",
        title="依赖文件存在已知漏洞组件",
        category="Dependency Vulnerability",
        severity="Medium",
        confidence="Low",
        pattern=re.compile(r"\b(struts2|log4j|jackson-databind|spring-webmvc)\b.*\b[0-9]+\.[0-9]+\.[0-9]+", re.IGNORECASE),
        recommendation="升级到安全版本，运行 osv-scanner/pip-audit/npm audit 检查依赖漏洞。",
    ),
    # --- Additional rules for multi-line / f-string vulnerability patterns ---

    Rule(
        rule_id="python-sql-fstring-formatting",
        title="SQL 查询通过 f-string 插值构造",
        category="SQL Injection",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(
            r"""(?ix)
            f['\"].*\b(SELECT|INSERT|UPDATE|DELETE|FROM|WHERE)\b.*\{
            """
        ),
        recommendation="使用参数化查询或 ORM 查询构造器，不要在 f-string 中拼接 SQL 变量。",
    ),
    Rule(
        rule_id="python-shell-command-fstring",
        title="shell=True 的子进程调用可能使用 f-string 拼接命令",
        category="Command Injection",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(
            r"""(?ix)
            subprocess\.\w+\s*\(
            .*?
            shell\s*=\s*True
            """
        ),
        recommendation="避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。",
    ),
    Rule(
        rule_id="python-shell-true-usage",
        title="使用了 shell=True 的子进程调用",
        category="Command Injection",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(r"shell\s*=\s*True"),
        recommendation="避免 shell=True，使用参数数组传参；如必须使用，严格校验和转义用户输入。",
    ),
    Rule(
        rule_id="python-path-traversal-file-param",
        title="文件路径参数可能来自用户请求输入",
        category="Path Traversal",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(
            r"""(?ix)
            request\.(?:args|form|values|json)\.get\s*\(
            \s*['\"](?:file|path|dir|folder|doc|name|filename|document|attachment|resource|img|image|src|target|download|upload|page|include|template)['\"]
            """
        ),
        recommendation="使用 os.path.realpath 规范化路径并校验是否在允许目录内，拒绝 .. 穿越。",
    ),
    Rule(
        rule_id="python-sql-execute-concat",
        title="execute() 调用使用了字符串拼接的 SQL",
        category="SQL Injection",
        severity="High",
        confidence="Medium",
        languages={"Python"},
        pattern=re.compile(
            r"""(?ix)
            \.execute\s*\(
            \s*\w+
            \s*\)
            """
        ),
        recommendation="使用参数化查询：execute(query, (param,))，不要将拼接字符串传入 execute()。",
    ),
]
