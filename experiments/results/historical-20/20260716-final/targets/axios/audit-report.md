# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\axios-1.x`
- Source files: 151
- Languages: JavaScript(145), TypeScript(6)
- Frameworks: Express
- Dependency files: package-lock.json, package.json, test/module/cjs/package.json, test/module/esm/package.json, test/module/ts-require-default/package.json, test/module/ts-require/package.json, test/module/ts/package.json, test/module/typings/cjs/package.json, test/module/typings/esm/package.json
- Entry points: 0
- Symbols indexed: 214
- Data-flow facts: 3

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 38
- Critical / High: 3
- Priority triage: 0
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 38
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 38
- Evidence ledger entries: 76

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 20 | 0.39s | Rule scanner completed with 20 finding(s). | experiments\results\historical-20\20260716-final\targets\axios\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 52 | 13.72s | Semgrep completed with 52 finding(s). | experiments\results\historical-20\20260716-final\targets\axios\tool-execution\semgrep-execution.json |
| gitleaks | completed | 2 | 0.62s | Gitleaks completed with 2 finding(s). | experiments\results\historical-20\20260716-final\targets\axios\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/notify.yml` | 51 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/npm-tag.yml` | 28 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| High | review | CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection') | `.github/workflows/publish.yml` | 84 | Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR". | Needs Verification | 0.33 |
| Medium | context | CWE-829: Inclusion of Functionality from Untrusted Control Sphere | `.github/dependabot.yml` | 3 | This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 27 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 35 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/ci.yml` | 45 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 27 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 33 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/codeql-analysis.yml` | 39 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/depsreview.yaml` | 12 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/depsreview.yaml` | 16 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/notify.yml` | 35 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/notify.yml` | 43 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/npm-tag.yml` | 17 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/npm-tag.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 22 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 30 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 50 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 53 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 56 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/pr.yml` | 60 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 21 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 26 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 33 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 36 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 41 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 51 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 67 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/publish.yml` | 75 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/stale.yml` | 15 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/utils.js` | 619 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-345: Insufficient Verification of Data Authenticity | `lib/utils.js` | 689 | The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message. | Candidate | 0.33 |
| Medium | context | Insecure Random | `lib/utils.js` | 691 | 安全场景使用不安全随机数生成器 | Candidate | 0.40 |
| Medium | context | CWE-353: Missing Support for Integrity Check | `sandbox/client.html` | 5 | This tag is missing an 'integrity' subresource integrity attribute. The 'integrity' attribute allows for the browser to verify that externally hosted files (for example from a CDN) are delivered without unexpected manipulation. Without this attribute, if an attacker can modify the externally hosted resource, this could lead to XSS and other types of attacks. To prevent this, include the base64-encoded cryptographic hash of the resource (file) you’re telling the browser to fetch in the 'integrity' attribute for all externally hosted files. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `sandbox/server.js` | 14 | Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first. | Candidate | 0.33 |
| Low | context | CWE-134: Use of Externally-Controlled Format String | `sandbox/server.js` | 23 | Detected string concatenation with a non-literal variable in a util.format / console.log function. If an attacker injects a format specifier in the string, it will forge the log message. Try to use constant values for the format string. | Candidate | 0.33 |

## Finding Details

### 1. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `76b30beab4ac`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/notify.yml:51`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/notify.yml:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 2. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `f3e0b845e4ca`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/npm-tag.yml:28`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/npm-tag.yml:28 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 3. Using variable interpolation `${{...}}` with `github` context data in a `run:` step could allow an attacker to inject their own code into the runner. This would allow them to steal secrets and code. `github` context data can have arbitrary user input and should be treated as untrusted. Instead, use an intermediate environment variable with `env:` to store the data and use the environment variable in the `run:` script. Be sure to use double-quotes the environment variable, like this: "$ENVVAR".

- Finding ID: `f8a57212f05c`
- Category: CWE-78: Improper Neutralization of Special Elements used in an OS Command ('OS Command Injection')
- Severity: High
- Confidence: Medium
- Location: `.github/workflows/publish.yml:84`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.run-shell-injection.run-shell-injection` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 4. This Dependabot configuration does not set a cooldown period. Newly published packages can be malicious or unstable. Add a `cooldown` block with `default-days: 7` to each `package-ecosystem` entry under `updates` to wait 7 days before proposing updates to newly published package versions. Reference: https://docs.github.com/en/code-security/dependabot/dependabot-version-updates/configuration-options-for-the-dependabot.yml-file#cooldown

- Finding ID: `2f4cfea556d6`
- Category: CWE-829: Inclusion of Functionality from Untrusted Control Sphere
- Severity: Medium
- Confidence: Medium
- Location: `.github/dependabot.yml:3`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/dependabot.yml:3 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `package_managers.dependabot.dependabot-missing-cooldown.dependabot-missing-cooldown` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 5. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6b63714ec1df`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 6. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9930cf1f691a`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:27`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 7. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `76c8ac64b247`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:35`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 8. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0ec09e3881fb`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/ci.yml:45`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/ci.yml:45 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 9. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3631ff019d8b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:27`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 10. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `451e5cdcc0e7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:33`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 11. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `f1330ade8894`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/codeql-analysis.yml:39`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/codeql-analysis.yml:39 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 12. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `42da00c13db0`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/depsreview.yaml:12`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/depsreview.yaml:12 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 13. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d6ba34eddd52`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/depsreview.yaml:16`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/depsreview.yaml:16 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 14. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d12629d84e6d`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/notify.yml:35`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/notify.yml:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 15. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `97ac83ad19c7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/notify.yml:43`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/notify.yml:43 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 16. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `3b25d75bbe7e`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/npm-tag.yml:17`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/npm-tag.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 17. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5af015bbbf0b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/npm-tag.yml:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/npm-tag.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 18. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `331a0b2b4c72`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:22`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:22 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 19. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `9e1c71dd4757`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:30`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:30 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 20. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `7c2504e84479`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:50`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:50 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 21. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `73f6ae3bf550`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:53`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:53 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 22. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `0d66e47f83b7`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:56`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:56 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 23. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ddeee50ceaf4`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/pr.yml:60`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/pr.yml:60 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 24. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `5db5331524e4`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:21`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:21 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 25. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c016d30ffe70`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:26`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:26 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 26. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `d2a4f9efc12b`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:33`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 27. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `eb5c2094f97f`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:36`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:36 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 28. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6c1cb5670974`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:41`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 29. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `c16279bff819`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:51`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 30. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `219af2d43d9f`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:67`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:67 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 31. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `ee312f9fbe29`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/publish.yml:75`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/publish.yml:75 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 32. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `edf670d30b59`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/stale.yml:15`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/stale.yml:15 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 33. 安全场景使用不安全随机数生成器

- Finding ID: `b449585545ef`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/utils.js:619`
- Scanner: rule-based-scanner

```text
str += alphabet[Math.random() * length|0]
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/utils.js:619 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

### 34. The target origin of the window.postMessage() API is set to "*". This could allow for information disclosure due to the possibility of any origin allowed to receive the message.

- Finding ID: `fb3b2b6f84eb`
- Category: CWE-345: Insufficient Verification of Data Authenticity
- Severity: Medium
- Confidence: Medium
- Location: `lib/utils.js:689`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | lib/utils.js:689 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.browser.security.wildcard-postmessage-configuration.wildcard-postmessage-configuration` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 35. 安全场景使用不安全随机数生成器

- Finding ID: `aa176b37ee76`
- Category: Insecure Random
- Severity: Medium
- Confidence: Medium
- Location: `lib/utils.js:691`
- Scanner: rule-based-scanner

```text
})(`axios@${Math.random()}`, []) : (cb) => setTimeout(cb);
```

Scanner evidence: 规则 `insecure-random` 命中了高风险代码模式。

Recommendation: 安全场景（Token、密钥、验证码）必须使用 secrets 模块或 crypto.getRandomValues。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在随机数生成调用; 随机数用于安全场景（Token/密钥等）; 验证弱随机数是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | lib/utils.js:691 |
| 存在随机数生成调用 | Unknown | - | - |
| 随机数用于安全场景（Token/密钥等） | Unknown | - | - |
| 使用了不安全随机数生成器 | Supported | rule-based-scanner | 规则 `insecure-random` 命中了高风险代码模式。 |
| 验证弱随机数是否可利用 | Unknown | - | - |

### 36. This tag is missing an 'integrity' subresource integrity attribute. The 'integrity' attribute allows for the browser to verify that externally hosted files (for example from a CDN) are delivered without unexpected manipulation. Without this attribute, if an attacker can modify the externally hosted resource, this could lead to XSS and other types of attacks. To prevent this, include the base64-encoded cryptographic hash of the resource (file) you’re telling the browser to fetch in the 'integrity' attribute for all externally hosted files.

- Finding ID: `d12d5d030ba9`
- Category: CWE-353: Missing Support for Integrity Check
- Severity: Medium
- Confidence: Medium
- Location: `sandbox/client.html:5`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | sandbox/client.html:5 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `html.security.audit.missing-integrity.missing-integrity` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 37. Detected possible user input going into a `path.join` or `path.resolve` function. This could possibly lead to a path traversal vulnerability,  where the attacker can access arbitrary files stored in the file system. Instead, be sure to sanitize or validate user input first.

- Finding ID: `85b786f26895`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `sandbox/server.js:14`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | sandbox/server.js:14 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.path-traversal.path-join-resolve-traversal.path-join-resolve-traversal` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 38. Detected string concatenation with a non-literal variable in a util.format / console.log function. If an attacker injects a format specifier in the string, it will forge the log message. Try to use constant values for the format string.

- Finding ID: `42882b59caf9`
- Category: CWE-134: Use of Externally-Controlled Format String
- Severity: Low
- Confidence: Medium
- Location: `sandbox/server.js:23`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `javascript.lang.security.audit.unsafe-formatstring.unsafe-formatstring` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | sandbox/server.js:23 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `javascript.lang.security.audit.unsafe-formatstring.unsafe-formatstring` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |
