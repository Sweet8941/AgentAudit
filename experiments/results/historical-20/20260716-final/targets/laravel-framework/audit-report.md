# AgentAudit-LookSec Audit Report

## Project Overview

- Audit mode: `standard`
- Project path: `E:\Code\semester6\AgentAudit\test\framework-13.x`
- Source files: 1449
- Languages: JavaScript(1), PHP(1444), SQL(1), Shell(3)
- Frameworks: Express, Laravel
- Dependency files: composer.json, src/Illuminate/Auth/composer.json, src/Illuminate/Broadcasting/composer.json, src/Illuminate/Bus/composer.json, src/Illuminate/Cache/composer.json, src/Illuminate/Collections/composer.json, src/Illuminate/Config/composer.json, src/Illuminate/Console/composer.json, src/Illuminate/Container/composer.json, src/Illuminate/Contracts/composer.json, src/Illuminate/Cookie/composer.json, src/Illuminate/Database/composer.json, src/Illuminate/Encryption/composer.json, src/Illuminate/Events/composer.json, src/Illuminate/Filesystem/composer.json, src/Illuminate/Hashing/composer.json, src/Illuminate/Http/composer.json, src/Illuminate/Log/composer.json, src/Illuminate/Macroable/composer.json, src/Illuminate/Mail/composer.json, src/Illuminate/Notifications/composer.json, src/Illuminate/Pagination/composer.json, src/Illuminate/Pipeline/composer.json, src/Illuminate/Queue/composer.json, src/Illuminate/Redis/composer.json, src/Illuminate/Routing/composer.json, src/Illuminate/Session/composer.json, src/Illuminate/Support/composer.json, src/Illuminate/Testing/composer.json, src/Illuminate/Translation/composer.json, src/Illuminate/Validation/composer.json, src/Illuminate/View/composer.json
- Entry points: 0
- Symbols indexed: 500
- Data-flow facts: 0

## Executive Summary

> Scanner findings are candidates. Treat only evidence-supported Verified or Confirmed items as validated vulnerabilities.

- Candidate findings: 93
- Critical / High: 54
- Priority triage: 16
- Verified / Confirmed: 0
- Rejected: 0
- Filtering statistics: `{}`
- LLM budget record: `{"total_calls": 0, "total_cost_cny": 0.0, "total_input_tokens": 0, "total_output_tokens": 0, "soft_limit_cny": 120.0, "hard_limit_cny": 150.0, "soft_limit_reached": false, "hard_limit_reached": false, "by_model": {}, "by_role": {}}`

## Agent Execution

No agent execution steps were recorded.

## Risk Summary

- Candidate findings: 93
- Reviewed findings: 0
- Validation artifacts: 0
- Evidence graphs: 93
- Evidence ledger entries: 190

## Tool Execution

| Scanner | Status | Findings | Duration | Message | Artifacts |
| --- | --- | ---: | ---: | --- | --- |
| rule-based-scanner | completed | 166 | 5.16s | Rule scanner completed with 166 finding(s). | experiments\results\historical-20\20260716-final\targets\laravel-framework\tool-execution\rule-based-scanner-execution.json |
| semgrep | completed | 41 | 21.86s | Semgrep completed with 41 finding(s). | experiments\results\historical-20\20260716-final\targets\laravel-framework\tool-execution\semgrep-execution.json |
| gitleaks | completed | 0 | 0.77s | Gitleaks completed with 0 finding(s). | experiments\results\historical-20\20260716-final\targets\laravel-framework\tool-execution\gitleaks-execution.json |

## Findings

| Severity | Triage | Category | File | Line | Title | Evidence Decision | Coverage |
| --- | --- | --- | --- | ---: | --- | --- | ---: |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Auth/Recaller.php` | 24 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Bus/DatabaseBatchRepository.php` | 262 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Bus/Queueable.php` | 193 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/ArrayStore.php` | 66 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 375 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 494 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/FileStore.php` | 223 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 306 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Encryption/Encrypter.php` | 151 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Events/CallQueuedListener.php` | 143 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Mail/Events/MessageSent.php` | 67 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Mail/Events/MessageSent.php` | 68 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Queue/CallQueuedHandler.php` | 54 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Queue/CallQueuedHandler.php` | 193 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Routing/Route.php` | 226 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | priority | Insecure Deserialization | `src/Illuminate/Session/Store.php` | 98 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 107 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 215 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DatabaseStore.php` | 369 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 114 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 159 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/DynamoDbStore.php` | 484 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 56 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 76 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| Critical | review | Insecure Deserialization | `src/Illuminate/Cache/RedisStore.php` | 304 | 不安全反序列化可能触发代码执行 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php` | 116 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Cache/RedisLock.php` | 51 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Cache/RedisStore.php` | 116 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Cache/RedisStore.php` | 133 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Console/Scheduling/Schedule.php` | 113 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Console/Scheduling/Schedule.php` | 182 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Concerns/ManagesTransactions.php` | 144 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Concerns/ManagesTransactions.php` | 260 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Connection.php` | 513 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/Connectors/MySqlConnector.php` | 27 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Secret Exposure | `src/Illuminate/Database/Schema/MySqlSchemaState.php` | 70 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Secret Exposure | `src/Illuminate/Database/Schema/MySqlSchemaState.php` | 86 | 疑似硬编码密钥或口令 | Needs Review | 0.60 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/SqlServerConnection.php` | 33 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/SqlServerConnection.php` | 41 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Database/SqlServerConnection.php` | 48 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | CWE-94: Improper Control of Generation of Code ('Code Injection') | `src/Illuminate/Filesystem/Filesystem.php` | 320 | Executing non-constant commands. This can lead to command injection. | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Filesystem/Filesystem.php` | 320 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 77 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 124 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 227 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 241 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 284 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Queue/RedisQueue.php` | 300 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Connections/PhpRedisConnection.php` | 406 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Connections/PhpRedisConnection.php` | 421 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Connections/PhpRedisConnection.php` | 447 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php` | 107 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php` | 144 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| High | review | Unsafe Evaluation | `src/Illuminate/Redis/Limiters/DurationLimiter.php` | 103 | 发现危险动态执行函数 | Needs Verification | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 37 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 40 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 48 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 81 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-1357: Reliance on Insufficiently Trustworthy Component | `.github/workflows/tests.yml` | 84 | GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 3 | Service 'memcached' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 8 | Service 'mysql' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-732: Incorrect Permission Assignment for Critical Resource | `docker-compose.yml` | 17 | Service 'redis' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 331 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 360 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 458 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection') | `src/Illuminate/Database/Connection.php` | 485 | Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Filesystem/Filesystem.php` | 270 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/ComposerScripts.php` | 58 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/ComposerScripts.php` | 62 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/ClearCompiledCommand.php` | 31 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/ClearCompiledCommand.php` | 35 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/UpCommand.php` | 38 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal') | `src/Illuminate/Foundation/Console/UpCommand.php` | 41 | Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to. | Candidate | 0.33 |
| Medium | context | CWE-601: URL Redirection to Untrusted Site ('Open Redirect') | `src/Illuminate/Routing/Router.php` | 259 | The `redirect()` method does not check its destination in any way. If you redirect to a URL provided by end-users, your application may be open to the unvalidated redirects security vulnerability. Consider using literal values or an allowlist to validate URLs. | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Auth/Notifications/VerifyEmail.php` | 66 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Auth/SessionGuard.php` | 728 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Auth/SessionGuard.php` | 738 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Cache/FileStore.php` | 256 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Cache/RedisTaggedCache.php` | 128 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Cache/TaggedCache.php` | 102 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Console/Scheduling/CallbackEvent.php` | 159 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Console/Scheduling/Event.php` | 210 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Console/Scheduling/Event.php` | 464 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Foundation/AliasLoader.php` | 103 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Http/Middleware/SetCacheHeaders.php` | 33 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Http/Request.php` | 552 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Routing/Middleware/ThrottleRequests.php` | 98 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Routing/Middleware/ThrottleRequests.php` | 171 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/Routing/Middleware/ThrottleRequests.php` | 173 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Compilers/Compiler.php` | 51 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Compilers/Concerns/CompilesComponents.php` | 48 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Component.php` | 102 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |
| Medium | context | Weak Cryptography | `src/Illuminate/View/Concerns/ManagesLayouts.php` | 171 | 使用弱加密算法或不安全哈希 | Candidate | 0.40 |

## Finding Details

### 1. 不安全反序列化可能触发代码执行

- Finding ID: `74f0058d2946`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Auth/Recaller.php:24`
- Scanner: multi-scanner

```text
$this->recaller = @unserialize($recaller, ['allowed_classes' => false]) ?: $recaller;
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Auth/Recaller.php:24 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 2. 不安全反序列化可能触发代码执行

- Finding ID: `a54f154d39d2`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Bus/DatabaseBatchRepository.php:262`
- Scanner: multi-scanner

```text
unserialize($batch->options),
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Bus/DatabaseBatchRepository.php:262 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 3. 不安全反序列化可能触发代码执行

- Finding ID: `cd99449310fb`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Bus/Queueable.php:193`
- Scanner: multi-scanner

```text
dispatch(tap(unserialize(array_shift($this->chained)), function ($next) {
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Bus/Queueable.php:193 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 4. 不安全反序列化可能触发代码执行

- Finding ID: `a955f2df849a`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/ArrayStore.php:66`
- Scanner: multi-scanner

```text
return $this->serializesValues ? unserialize($item['value']) : $item['value'];
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/ArrayStore.php:66 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 5. 不安全反序列化可能触发代码执行

- Finding ID: `2ec5c776aca9`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/DatabaseStore.php:375`
- Scanner: multi-scanner

```text
return unserialize($value);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/DatabaseStore.php:375 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 6. 不安全反序列化可能触发代码执行

- Finding ID: `4ebd0eafa34d`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/DynamoDbStore.php:494`
- Scanner: multi-scanner

```text
return unserialize($value);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/DynamoDbStore.php:494 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 7. 不安全反序列化可能触发代码执行

- Finding ID: `5fb143f90666`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/FileStore.php:223`
- Scanner: multi-scanner

```text
$data = unserialize(substr($contents, 10));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/FileStore.php:223 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 8. 不安全反序列化可能触发代码执行

- Finding ID: `fbf8f8040fab`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Cache/RedisStore.php:306`
- Scanner: multi-scanner

```text
return is_numeric($value) ? $value : unserialize($value);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Cache/RedisStore.php:306 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 9. 不安全反序列化可能触发代码执行

- Finding ID: `59073c0012f8`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Encryption/Encrypter.php:151`
- Scanner: multi-scanner

```text
return $unserialize ? unserialize($decrypted) : $decrypted;
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Encryption/Encrypter.php:151 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 10. 不安全反序列化可能触发代码执行

- Finding ID: `8acc05327f54`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Events/CallQueuedListener.php:143`
- Scanner: multi-scanner

```text
$this->data = unserialize($this->data);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Events/CallQueuedListener.php:143 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 11. 不安全反序列化可能触发代码执行

- Finding ID: `6c545e801a0a`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Mail/Events/MessageSent.php:67`
- Scanner: multi-scanner

```text
$this->message = unserialize(base64_decode($data['message']));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Mail/Events/MessageSent.php:67 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 12. 不安全反序列化可能触发代码执行

- Finding ID: `ce1975e79815`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Mail/Events/MessageSent.php:68`
- Scanner: multi-scanner

```text
$this->data = unserialize(base64_decode($data['data']));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Mail/Events/MessageSent.php:68 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 13. 不安全反序列化可能触发代码执行

- Finding ID: `75507150254f`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Queue/CallQueuedHandler.php:54`
- Scanner: multi-scanner

```text
$job, unserialize($data['command'])
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Queue/CallQueuedHandler.php:54 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 14. 不安全反序列化可能触发代码执行

- Finding ID: `a11fb89dd0b6`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Queue/CallQueuedHandler.php:193`
- Scanner: multi-scanner

```text
$command = unserialize($data['command']);
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Queue/CallQueuedHandler.php:193 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 15. 不安全反序列化可能触发代码执行

- Finding ID: `43d23d57c14c`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Routing/Route.php:226`
- Scanner: multi-scanner

```text
$callable = unserialize($this->action['uses'])->getClosure();
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Routing/Route.php:226 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 16. 不安全反序列化可能触发代码执行

- Finding ID: `3ad3b2eebfd7`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: High
- Location: `src/Illuminate/Session/Store.php:98`
- Scanner: multi-scanner

```text
$data = @unserialize($this->prepareForUnserialize($data));
```

Scanner evidence: rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 | semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location.

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | src/Illuminate/Session/Store.php:98 |
| 存在反序列化函数调用 | Supported | multi-scanner | rule-based-scanner: 规则 `insecure-deserialization` 命中了高风险代码模式。 \| semgrep: Semgrep rule `php.lang.security.unserialize-use.unserialize-use` matched this code location. |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 17. 不安全反序列化可能触发代码执行

- Finding ID: `5f60e5db5384`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DatabaseStore.php:107`
- Scanner: rule-based-scanner

```text
return $this->unserialize($cache->value);
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DatabaseStore.php:107 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 18. 不安全反序列化可能触发代码执行

- Finding ID: `d49871bbda84`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DatabaseStore.php:215`
- Scanner: rule-based-scanner

```text
$current = $this->unserialize($cache->value);
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DatabaseStore.php:215 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 19. 不安全反序列化可能触发代码执行

- Finding ID: `a2d367f190ea`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DatabaseStore.php:369`
- Scanner: rule-based-scanner

```text
protected function unserialize($value)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DatabaseStore.php:369 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 20. 不安全反序列化可能触发代码执行

- Finding ID: `25f9ef642fd2`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DynamoDbStore.php:114`
- Scanner: rule-based-scanner

```text
return $this->unserialize(
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DynamoDbStore.php:114 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 21. 不安全反序列化可能触发代码执行

- Finding ID: `2708c106476e`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DynamoDbStore.php:159`
- Scanner: rule-based-scanner

```text
$value = $this->unserialize(
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DynamoDbStore.php:159 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 22. 不安全反序列化可能触发代码执行

- Finding ID: `d2a6d161ba26`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/DynamoDbStore.php:484`
- Scanner: rule-based-scanner

```text
protected function unserialize($value)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/DynamoDbStore.php:484 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 23. 不安全反序列化可能触发代码执行

- Finding ID: `4ae4607f932d`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:56`
- Scanner: rule-based-scanner

```text
return ! is_null($value) ? $this->unserialize($value) : null;
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:56 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 24. 不安全反序列化可能触发代码执行

- Finding ID: `a0479b651b30`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:76`
- Scanner: rule-based-scanner

```text
$results[$keys[$index]] = ! is_null($value) ? $this->unserialize($value) : null;
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:76 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 25. 不安全反序列化可能触发代码执行

- Finding ID: `8fea6ce81e29`
- Category: Insecure Deserialization
- Severity: Critical
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:304`
- Scanner: rule-based-scanner

```text
protected function unserialize($value)
```

Scanner evidence: 规则 `insecure-deserialization` 命中了高风险代码模式。

Recommendation: 使用 JSON 等安全序列化格式；Python 用 pickle 仅限可信数据，Java 用白名单过滤。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 反序列化数据来源可被外部控制; Source 到 Sink 传播路径可解释; 缺少类型校验或沙箱隔离; 验证反序列化是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:304 |
| 存在反序列化函数调用 | Supported | rule-based-scanner | 规则 `insecure-deserialization` 命中了高风险代码模式。 |
| 反序列化数据来源可被外部控制 | Unknown | - | - |
| Source 到 Sink 传播路径可解释 | Unknown | - | - |
| 缺少类型校验或沙箱隔离 | Unknown | - | - |
| 验证反序列化是否可利用 | Unknown | - | - |

### 26. 发现危险动态执行函数

- Finding ID: `b3a18547a3f0`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php:116`
- Scanner: rule-based-scanner

```text
$connection->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Broadcasting/Broadcasters/RedisBroadcaster.php:116 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 27. 发现危险动态执行函数

- Finding ID: `0b372935dde1`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisLock.php:51`
- Scanner: rule-based-scanner

```text
return (bool) $this->redis->eval(LuaScripts::releaseLock(), 1, $this->name, $this->owner);
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisLock.php:51 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 28. 发现危险动态执行函数

- Finding ID: `7733dbbe23fd`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:116`
- Scanner: rule-based-scanner

```text
$this->connection()->exec();
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:116 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 29. 发现危险动态执行函数

- Finding ID: `141b55c1219e`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisStore.php:133`
- Scanner: rule-based-scanner

```text
return (bool) $this->connection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisStore.php:133 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 30. 发现危险动态执行函数

- Finding ID: `d04551f6a654`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Schedule.php:113`
- Scanner: rule-based-scanner

```text
return $this->exec(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Schedule.php:113 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 31. 发现危险动态执行函数

- Finding ID: `80688396425d`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Schedule.php:182`
- Scanner: rule-based-scanner

```text
public function exec($command, array $parameters = [])
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Schedule.php:182 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 32. 发现危险动态执行函数

- Finding ID: `6bbf65101955`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Concerns/ManagesTransactions.php:144`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Concerns/ManagesTransactions.php:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 33. 发现危险动态执行函数

- Finding ID: `8dad2025674a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Concerns/ManagesTransactions.php:260`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Concerns/ManagesTransactions.php:260 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 34. 发现危险动态执行函数

- Finding ID: `0fcbbb62f589`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:513`
- Scanner: rule-based-scanner

```text
$change = $this->getPdo()->exec($query) !== false
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Connection.php:513 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 35. 发现危险动态执行函数

- Finding ID: `77def8622414`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Connectors/MySqlConnector.php:27`
- Scanner: rule-based-scanner

```text
$connection->exec("use `{$config['database']}`;");
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Connectors/MySqlConnector.php:27 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 36. 疑似硬编码密钥或口令

- Finding ID: `343811da785a`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Schema/MySqlSchemaState.php:70`
- Scanner: rule-based-scanner

```text
$process = $this->makeProcess('mysql --host="${:LARAVEL_LOAD_HOST}" --port="${:LARAVEL_LOAD_PORT}" --user="${:LARAVEL_LOAD_USER}" --password="${:LARAVEL_LOAD_PASSWORD}" --database="${:LARAVEL_LOAD_DATABASE}" < "${:LARAVEL_LOAD_PATH}"');
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Schema/MySqlSchemaState.php:70 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 37. 疑似硬编码密钥或口令

- Finding ID: `3106eb676e51`
- Category: Secret Exposure
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/Schema/MySqlSchemaState.php:86`
- Scanner: rule-based-scanner

```text
return 'mysqldump '.$gtidPurged.' --column-statistics=0 --skip-add-drop-table --skip-add-locks --skip-comments --skip-set-charset --tz-utc --host="${:LARAVEL_LOAD_HOST}" --port="${:LARAVEL_LOAD_PORT}" --user="${:LARAVEL_LOAD_USER}" --password="${:LARAVEL_LOAD_PASSWORD}" "${:LARAVEL_LOAD_DATABASE}"';
```

Scanner evidence: 规则 `hardcoded-secret-generic` 命中了高风险代码模式。

Recommendation: 将密钥迁移到环境变量或密钥管理系统，并立即轮换已泄露凭据。

Evidence obligation graph:

- Decision: Needs Review
- Coverage: 0.60
- Missing evidence: 不是明显示例占位符; 生成本地复核清单

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/Schema/MySqlSchemaState.php:86 |
| 值形态符合密钥、Token、密码或私钥特征 | Supported | rule-based-scanner | 命中密钥形态或敏感变量名规则。 |
| 不是明显示例占位符 | Unknown | - | - |
| 需要轮换或迁移到密钥管理 | Supported | knowledge-base-agent | 密钥泄露修复模板要求轮换凭据并迁移到安全存储。 |
| 生成本地复核清单 | Unknown | - | - |

### 38. 发现危险动态执行函数

- Finding ID: `8ae3824092c8`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/SqlServerConnection.php:33`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec('BEGIN TRAN');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/SqlServerConnection.php:33 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 39. 发现危险动态执行函数

- Finding ID: `f0fea11c5262`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/SqlServerConnection.php:41`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec('COMMIT TRAN');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/SqlServerConnection.php:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 40. 发现危险动态执行函数

- Finding ID: `f78eadb07eab`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Database/SqlServerConnection.php:48`
- Scanner: rule-based-scanner

```text
$this->getPdo()->exec('ROLLBACK TRAN');
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Database/SqlServerConnection.php:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 41. Executing non-constant commands. This can lead to command injection.

- Finding ID: `480d235b283a`
- Category: CWE-94: Improper Control of Generation of Code ('Code Injection')
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Filesystem/Filesystem.php:320`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Filesystem/Filesystem.php:320 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.exec-use.exec-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 42. 发现危险动态执行函数

- Finding ID: `3b1c7186e091`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Filesystem/Filesystem.php:320`
- Scanner: rule-based-scanner

```text
exec("mklink /{$mode} ".escapeshellarg($link).' '.escapeshellarg($target));
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Filesystem/Filesystem.php:320 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 43. 发现危险动态执行函数

- Finding ID: `bc08741c3774`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:77`
- Scanner: rule-based-scanner

```text
return $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:77 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 44. 发现危险动态执行函数

- Finding ID: `7cd42cd4fa22`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:124`
- Scanner: rule-based-scanner

```text
$this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:124 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 45. 发现危险动态执行函数

- Finding ID: `5c68e1d90cea`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:227`
- Scanner: rule-based-scanner

```text
return $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:227 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 46. 发现危险动态执行函数

- Finding ID: `e0e0cfeea78c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:241`
- Scanner: rule-based-scanner

```text
$nextJob = $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:241 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 47. 发现危险动态执行函数

- Finding ID: `b2b32c756421`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:284`
- Scanner: rule-based-scanner

```text
$this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:284 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 48. 发现危险动态执行函数

- Finding ID: `d081ba8d80a9`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Queue/RedisQueue.php:300`
- Scanner: rule-based-scanner

```text
return $this->getConnection()->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Queue/RedisQueue.php:300 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 49. 发现危险动态执行函数

- Finding ID: `aaf85913f05a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Connections/PhpRedisConnection.php:406`
- Scanner: rule-based-scanner

```text
: tap($pipeline, $callback)->exec();
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Connections/PhpRedisConnection.php:406 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 50. 发现危险动态执行函数

- Finding ID: `b1d57207228c`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Connections/PhpRedisConnection.php:421`
- Scanner: rule-based-scanner

```text
: tap($transaction, $callback)->exec();
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Connections/PhpRedisConnection.php:421 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 51. 发现危险动态执行函数

- Finding ID: `4d213b230f94`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Connections/PhpRedisConnection.php:447`
- Scanner: rule-based-scanner

```text
public function eval($script, $numberOfKeys, ...$arguments)
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Connections/PhpRedisConnection.php:447 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 52. 发现危险动态执行函数

- Finding ID: `b1b28346e88d`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:107`
- Scanner: rule-based-scanner

```text
return $this->redis->eval(...array_merge(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:107 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 53. 发现危险动态执行函数

- Finding ID: `f30c1e0e3038`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:144`
- Scanner: rule-based-scanner

```text
$this->redis->eval($this->releaseScript(), 1, $key, $id);
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Limiters/ConcurrencyLimiter.php:144 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 54. 发现危险动态执行函数

- Finding ID: `4a8fba95b33a`
- Category: Unsafe Evaluation
- Severity: High
- Confidence: Medium
- Location: `src/Illuminate/Redis/Limiters/DurationLimiter.php:103`
- Scanner: rule-based-scanner

```text
$results = $this->redis->eval(
```

Scanner evidence: 规则 `dangerous-eval` 命中了高风险代码模式。

Recommendation: 移除动态执行逻辑；如必须保留，应使用受限解释器并隔离执行环境。

Evidence obligation graph:

- Decision: Needs Verification
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Redis/Limiters/DurationLimiter.php:103 |
| 存在危险 Sink 或安全敏感操作 | Supported | rule-based-scanner | 规则 `dangerous-eval` 命中了高风险代码模式。 |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 55. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `6958c2f511e6`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:37`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:37 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 56. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `42e35fb865fd`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:40`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:40 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 57. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `f79d5592ed02`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:48`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:48 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 58. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `075e8ade4e5c`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:81`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:81 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 59. GitHub Actions step uses a mutable tag or branch reference. Tags and branch names can be silently repointed by the action owner, enabling supply-chain attacks — as seen in the trivy-action and kics-github-action compromises. Pin the reference to a full 40-character commit SHA instead, e.g. `uses: actions/checkout@8ade135a41bc03ea155e62e844d188df1ea18608`.

- Finding ID: `57c5ddae61d2`
- Category: CWE-1357: Reliance on Insufficiently Trustworthy Component
- Severity: Medium
- Confidence: Medium
- Location: `.github/workflows/tests.yml:84`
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
| 定位到具体文件与代码行 | Supported | semgrep | .github/workflows/tests.yml:84 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `yaml.github-actions.security.github-actions-mutable-action-tag.github-actions-mutable-action-tag` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 60. Service 'memcached' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `50052b1aa013`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:3`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:3 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 61. Service 'mysql' is running with a writable root filesystem. This may allow malicious applications to download and run additional payloads, or modify container files. If an application inside a container has to save something temporarily consider using a tmpfs. Add 'read_only: true' to this service to prevent this.

- Finding ID: `4a6c47cc0d6f`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:8`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:8 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 62. Service 'redis' allows for privilege escalation via setuid or setgid binaries. Add 'no-new-privileges:true' in 'security_opt' to prevent this.

- Finding ID: `2a2dbd82e893`
- Category: CWE-732: Incorrect Permission Assignment for Critical Resource
- Severity: Medium
- Confidence: Medium
- Location: `docker-compose.yml:17`
- Scanner: multi-scanner

```text
requires login
```

Scanner evidence: semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. | semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | multi-scanner | docker-compose.yml:17 |
| 存在危险 Sink 或安全敏感操作 | Supported | multi-scanner | semgrep: Semgrep rule `yaml.docker-compose.security.no-new-privileges.no-new-privileges` matched this code location. \| semgrep: Semgrep rule `yaml.docker-compose.security.writable-filesystem-service.writable-filesystem-service` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 63. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `b684d31ab636`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:331`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:331 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 64. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `097462720aee`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:360`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:360 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 65. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `74f42970ee01`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:458`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:458 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 66. Detected string concatenation with a non-literal variable in a Doctrine DBAL query method. This could lead to SQL injection if the variable is user-controlled and not properly sanitized. In order to prevent SQL injection, use parameterized queries or prepared statements instead.

- Finding ID: `870eafc24278`
- Category: CWE-89: Improper Neutralization of Special Elements used in an SQL Command ('SQL Injection')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Database/Connection.php:485`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Database/Connection.php:485 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.doctrine.security.audit.doctrine-dbal-dangerous-query.doctrine-dbal-dangerous-query` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 67. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `442522b83343`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Filesystem/Filesystem.php:270`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Filesystem/Filesystem.php:270 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 68. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `f9cec54c4c5f`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/ComposerScripts.php:58`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/ComposerScripts.php:58 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 69. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `11c89a264346`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/ComposerScripts.php:62`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/ComposerScripts.php:62 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 70. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `4b81f86b3784`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/ClearCompiledCommand.php:31`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/ClearCompiledCommand.php:31 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 71. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `0f0daaf60306`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/ClearCompiledCommand.php:35`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/ClearCompiledCommand.php:35 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 72. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `57952405b1d1`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/UpCommand.php:38`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/UpCommand.php:38 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 73. Using user input when deleting files with `unlink()` is potentially dangerous. A malicious actor could use this to modify or access files they have no right to.

- Finding ID: `fa3a8aeeca36`
- Category: CWE-22: Improper Limitation of a Pathname to a Restricted Directory ('Path Traversal')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/Console/UpCommand.php:41`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.33
- Missing evidence: 存在外部可控输入或敏感数据来源; Source 到 Sink 的传播路径可解释; 缺少参数化、过滤、鉴权或边界校验; 具备可复现验证或安全复核结果

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Foundation/Console/UpCommand.php:41 |
| 存在危险 Sink 或安全敏感操作 | Supported | semgrep | Semgrep rule `php.lang.security.unlink-use.unlink-use` matched this code location. |
| 存在外部可控输入或敏感数据来源 | Unknown | - | - |
| Source 到 Sink 的传播路径可解释 | Unknown | - | - |
| 缺少参数化、过滤、鉴权或边界校验 | Unknown | - | - |
| 具备可复现验证或安全复核结果 | Unknown | - | - |

### 74. The `redirect()` method does not check its destination in any way. If you redirect to a URL provided by end-users, your application may be open to the unvalidated redirects security vulnerability. Consider using literal values or an allowlist to validate URLs.

- Finding ID: `222d822ee347`
- Category: CWE-601: URL Redirection to Untrusted Site ('Open Redirect')
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Router.php:259`
- Scanner: semgrep

```text
requires login
```

Scanner evidence: Semgrep rule `php.symfony.security.audit.symfony-non-literal-redirect.symfony-non-literal-redirect` matched this code location.

Recommendation: 复核该数据流是否可达，并按规则说明改用安全 API 或参数化处理。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 重定向目标来自外部输入; 缺少目标白名单校验; 验证重定向是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | semgrep | src/Illuminate/Routing/Router.php:259 |
| 存在重定向函数调用 | Supported | semgrep | Semgrep rule `php.symfony.security.audit.symfony-non-literal-redirect.symfony-non-literal-redirect` matched this code location. |
| 重定向目标来自外部输入 | Unknown | - | - |
| 缺少目标白名单校验 | Unknown | - | - |
| 验证重定向是否可利用 | Unknown | - | - |

### 75. 使用弱加密算法或不安全哈希

- Finding ID: `c2967ce89a2e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Auth/Notifications/VerifyEmail.php:66`
- Scanner: rule-based-scanner

```text
'hash' => sha1($notifiable->getEmailForVerification()),
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Auth/Notifications/VerifyEmail.php:66 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 76. 使用弱加密算法或不安全哈希

- Finding ID: `0350946a4183`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Auth/SessionGuard.php:728`
- Scanner: rule-based-scanner

```text
return 'login_'.$this->name.'_'.sha1(static::class);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Auth/SessionGuard.php:728 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 77. 使用弱加密算法或不安全哈希

- Finding ID: `375c11d40b35`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Auth/SessionGuard.php:738`
- Scanner: rule-based-scanner

```text
return 'remember_'.$this->name.'_'.sha1(static::class);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Auth/SessionGuard.php:738 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 78. 使用弱加密算法或不安全哈希

- Finding ID: `3ce96b1e334b`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Cache/FileStore.php:256`
- Scanner: rule-based-scanner

```text
$parts = array_slice(str_split($hash = sha1($key), 2), 0, 2);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/FileStore.php:256 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 79. 使用弱加密算法或不安全哈希

- Finding ID: `fcdf6350b1d4`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Cache/RedisTaggedCache.php:128`
- Scanner: rule-based-scanner

```text
$fullKey = $this->store->getPrefix().sha1($namespace).':'.$key;
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/RedisTaggedCache.php:128 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 80. 使用弱加密算法或不安全哈希

- Finding ID: `cf791ee60fb7`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Cache/TaggedCache.php:102`
- Scanner: rule-based-scanner

```text
return sha1($this->tags->getNamespace()).':'.$key;
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Cache/TaggedCache.php:102 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 81. 使用弱加密算法或不安全哈希

- Finding ID: `0bbc48efa4ce`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/CallbackEvent.php:159`
- Scanner: rule-based-scanner

```text
return 'framework/schedule-'.sha1($this->description);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/CallbackEvent.php:159 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 82. 使用弱加密算法或不安全哈希

- Finding ID: `d1ed219bf644`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Event.php:210`
- Scanner: rule-based-scanner

```text
return 'framework'.DIRECTORY_SEPARATOR.'schedule-'.sha1($this->expression.$this->command);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Event.php:210 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 83. 使用弱加密算法或不安全哈希

- Finding ID: `c6d6f00211c9`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Console/Scheduling/Event.php:464`
- Scanner: rule-based-scanner

```text
$this->sendOutputTo(storage_path('logs/schedule-'.sha1($this->mutexName()).'.log'));
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Console/Scheduling/Event.php:464 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 84. 使用弱加密算法或不安全哈希

- Finding ID: `b1e64747768f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Foundation/AliasLoader.php:103`
- Scanner: rule-based-scanner

```text
if (is_file($path = storage_path('framework/cache/facade-'.sha1($alias).'.php'))) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Foundation/AliasLoader.php:103 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 85. 使用弱加密算法或不安全哈希

- Finding ID: `7556b3acb320`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Http/Middleware/SetCacheHeaders.php:33`
- Scanner: rule-based-scanner

```text
$options['etag'] = md5($response->getContent());
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Http/Middleware/SetCacheHeaders.php:33 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 86. 使用弱加密算法或不安全哈希

- Finding ID: `c35e8a30a08c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Http/Request.php:552`
- Scanner: rule-based-scanner

```text
return sha1(implode('|', array_merge(
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Http/Request.php:552 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 87. 使用弱加密算法或不安全哈希

- Finding ID: `eb2e68f13018`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Middleware/ThrottleRequests.php:98`
- Scanner: rule-based-scanner

```text
'key' => md5($limiterName.$limit->key),
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Routing/Middleware/ThrottleRequests.php:98 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 88. 使用弱加密算法或不安全哈希

- Finding ID: `e061a9d0013f`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Middleware/ThrottleRequests.php:171`
- Scanner: rule-based-scanner

```text
return sha1($user->getAuthIdentifier());
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Routing/Middleware/ThrottleRequests.php:171 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 89. 使用弱加密算法或不安全哈希

- Finding ID: `76752ece708e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/Routing/Middleware/ThrottleRequests.php:173`
- Scanner: rule-based-scanner

```text
return sha1($route->getDomain().'|'.$request->ip());
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/Routing/Middleware/ThrottleRequests.php:173 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 90. 使用弱加密算法或不安全哈希

- Finding ID: `3ae34cea9942`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Compilers/Compiler.php:51`
- Scanner: rule-based-scanner

```text
return $this->cachePath.'/'.sha1($path).'.php';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Compilers/Compiler.php:51 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 91. 使用弱加密算法或不安全哈希

- Finding ID: `ae4df671f32e`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Compilers/Concerns/CompilesComponents.php:48`
- Scanner: rule-based-scanner

```text
static::$componentHashStack[] = $hash = sha1($component);
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Compilers/Concerns/CompilesComponents.php:48 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 92. 使用弱加密算法或不安全哈希

- Finding ID: `9f20fc4c4dc8`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Component.php:102`
- Scanner: rule-based-scanner

```text
if (! is_file($viewFile = $directory.'/'.sha1($contents).'.blade.php')) {
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Component.php:102 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |

### 93. 使用弱加密算法或不安全哈希

- Finding ID: `25b0f923228c`
- Category: Weak Cryptography
- Severity: Medium
- Confidence: Medium
- Location: `src/Illuminate/View/Concerns/ManagesLayouts.php:171`
- Scanner: rule-based-scanner

```text
static::$parentPlaceholder[$section] = '##parent-placeholder-'.sha1($section).'##';
```

Scanner evidence: 规则 `weak-cryptography` 命中了高风险代码模式。

Recommendation: 使用 SHA-256+ 或 AES-GCM 替代弱算法，禁止 MD5/SHA1 用于安全场景。

Evidence obligation graph:

- Decision: Candidate
- Coverage: 0.40
- Missing evidence: 存在加密算法调用; 影响数据机密性或完整性; 验证弱加密是否可利用

| Node | Status | Source | Detail |
| --- | --- | --- | --- |
| 定位到具体文件与代码行 | Supported | rule-based-scanner | src/Illuminate/View/Concerns/ManagesLayouts.php:171 |
| 存在加密算法调用 | Unknown | - | - |
| 使用了不安全算法（MD5/DES/ECB等） | Supported | rule-based-scanner | 规则 `weak-cryptography` 命中了高风险代码模式。 |
| 影响数据机密性或完整性 | Unknown | - | - |
| 验证弱加密是否可利用 | Unknown | - | - |
