# DeepAudit 安全审计报告

---

## 报告信息

| 属性 | 内容 |
|----------|-------|
| **项目名称** | Gogs-0.13.3-vulnerable |
| **任务 ID** | `5fc5579c...` |
| **生成时间** | 2026-07-16 14:00:27 |
| **任务状态** | COMPLETED |
| **耗时** | 6.5 分钟 |

## 执行摘要

**安全评分: 0/100** [未通过]
*严重 - 需要立即进行修复*

### 漏洞发现概览

| 严重程度 | 数量 | 已验证 |
|----------|-------|----------|
| **高危 (HIGH)** | 7 | 1 |
| **中危 (MEDIUM)** | 7 | 0 |
| **低危 (LOW)** | 2 | 0 |
| **总计** | 16 | 1 |

### 审计指标

- **分析文件数:** 2377 / 2377
- **Agent 迭代次数:** 55
- **工具调用次数:** 82
- **Token 消耗:** 1,605,170
- **生成的 PoC:** 1

## 高危 (High) 漏洞

### HIGH-1: internal/cmd/web.go:602 - 仓库归档下载，可能存在路径遍历

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 60%

**漏洞描述:**

internal/cmd/web.go:602 - 仓库归档下载，可能存在路径遍历

---

### HIGH-2: internal/cmd/web.go:222-223 - SSH密钥添加，可能存在XSS或注入

**[未验证]** | 类型: `xss`

**AI 置信度:** 60%

**漏洞描述:**

internal/cmd/web.go:222-223 - SSH密钥添加，可能存在XSS或注入

---

### HIGH-3: Xss in view_content.tmpl

**[已验证]** [含 PoC] | 类型: `xss`

**AI 置信度:** 95%

**漏洞描述:**

Multiple templates use the 'Safe' template function which marks content as safe HTML, bypassing Go's automatic HTML escaping. When user-controlled data like issue titles, poster names, or milestone names are passed through the 'Safe' filter, it allows stored XSS attacks.

**漏洞代码:**

```text
{{.i18n.Tr "repo.issues.commented_at" .Issue.HashTag $createdStr | Safe}}
```

**修复建议:**

请根据具体情况修复此安全问题

**概念验证 (PoC):**

*攻击者可以在 issue 评论中注入恶意 HTML/JavaScript，当其他用户查看 issue 时触发 XSS*

**复现步骤:**

1. 1. 攻击者创建一个 issue 评论，在评论内容中包含 XSS payload
2. 2. 评论内容中的 .Issue.HashTag 或 $createdStr 包含恶意代码
3. 3. 当其他用户查看该 issue 时，模板使用 Safe 过滤器渲染，payload 被执行

**PoC 代码:**

```
<img src=x onerror=alert(document.cookie)>
```

---

### HIGH-4: Stored XSS via Safe filter in issue view title template

**[未验证]** | 类型: `xss`

**AI 置信度:** 70%

**漏洞描述:**

The issue view title template uses the 'Safe' filter with user-controlled poster names. The .Issue.Poster.Name and .Issue.Poster.DisplayName values come from user registration data and can contain malicious HTML/JavaScript. When rendered with the Safe filter, Go's auto-escaping is bypassed, allowing stored XSS.

**漏洞代码:**

```text
{{$.i18n.Tr "repo.issues.opened_by" $createdStr .Issue.Poster.HomeURLPath .Issue.Poster.Name | Safe}}
```

**修复建议:**

Use Sanitize filter before Safe: {{$.i18n.Tr "repo.issues.opened_by" $createdStr .Issue.Poster.HomeURLPath (.Issue.Poster.Name | Sanitize) | Safe}}

---

### HIGH-5: Stored XSS via Safe filter in issue list template

**[未验证]** | 类型: `xss`

**AI 置信度:** 70%

**漏洞描述:**

The issue list template uses 'Sanitize | Safe' for poster display name, but the Sanitize filter (bluemonday UGCPolicy) allows many HTML tags including <a>, <img>, <b>, <i>, etc. This means an attacker can inject HTML content like <img src=x onerror=alert(1)> or <a href=javascript:alert(1)> into their display name, which will be rendered unsanitized.

**漏洞代码:**

```text
{{$.i18n.Tr "repo.issues.opened_by" $timeStr .Poster.HomeURLPath .Poster.DisplayName | Sanitize | Safe}}
```

**修复建议:**

Use a stricter sanitization policy that removes event handlers and javascript: URLs, or escape the display name before passing to the template

---

### HIGH-6: SQL injection in legacy table import sequence reset

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 70%

**漏洞描述:**

Similar SQL injection vulnerability in the importLegacyTables function where rawTableName is used in fmt.Sprintf for PostgreSQL sequence reset. The table name is derived from the struct type name and mapped through snakeMapper, but is still concatenated directly into SQL without parameterization.

**漏洞代码:**

```text
if _, err = x.Exec(fmt.Sprintf(`SELECT setval('%s', COALESCE((SELECT MAX(id)+1 FROM "%s"), 1), false);`, seqName, rawTableName)); err != nil {
```

**修复建议:**

Use parameterized queries and validate table names against a whitelist of allowed table names.

---

### HIGH-7: internal/cmd/web.go:633-635 - API路由无CSRF保护（注释提到TODO）

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

internal/cmd/web.go:633-635 - API路由无CSRF保护（注释提到TODO）

---

## 中危 (Medium) 漏洞

### MEDIUM-1: robots.txt路径构造使用filepath.Join可能存在路径遍历

**[未验证]** | 类型: `other`

**AI 置信度:** 70%

**漏洞描述:**

在web.go中，使用 filepath.Join(conf.CustomDir(), 'robots.txt') 构造robots.txt文件路径。如果 CustomDir 可被用户控制（例如通过配置文件），攻击者可能利用路径遍历读取任意文件。

**漏洞代码:**

```text
m.Get("/robots.txt", func(c *context.Context) {
    robotsPath := filepath.Join(conf.CustomDir(), "robots.txt")
    if !com.IsFile(robotsPath) {
        c.Error(http.StatusNotFound)
        return
    }
    ...
```

**修复建议:**

验证 CustomDir 路径的安全性，确保其不会被用户控制。使用 filepath.Clean 清理路径，并限制 robots.txt 只能从预期的目录中读取。

---

### MEDIUM-2: Potential path traversal in robots.txt file serving

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 70%

**漏洞描述:**

The robots.txt route uses filepath.Join(conf.CustomDir(), 'robots.txt') to construct the file path. If conf.CustomDir() can be influenced by user input or configuration, an attacker could potentially read arbitrary files by controlling the custom directory path. While the immediate risk is limited because CustomDir is typically set from configuration, the use of filepath.Join with a configurable base path is a security concern.

**漏洞代码:**

```text
m.Get("/robots.txt", func(w http.ResponseWriter, r *http.Request) {
    if conf.HasRobotsTxt {
        http.ServeFile(w, r, filepath.Join(conf.CustomDir(), "robots.txt"))
    }
```

**修复建议:**

Validate that the resolved path is within the expected directory using filepath.Abs and strings.HasPrefix checks. Consider using a fixed path for robots.txt.

---

### MEDIUM-3: 文件上传功能可能允许任意文件上传

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

仓库文件上传功能 /_upload/* 和 /upload-file 允许用户上传文件到服务器，如果未正确验证文件类型和路径可能导致任意文件写入

---

### MEDIUM-4: 附件下载未验证用户权限

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

GET /attachments/:uuid 路由仅通过UUID获取附件，未验证当前用户是否有权限访问该附件，可能导致未授权访问

---

### MEDIUM-5: robots.txt路径构造可能存在路径遍历

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

使用filepath.Join(conf.CustomDir(), 'robots.txt')构造文件路径，如果CustomDir可被用户控制可能导致路径遍历

---

### MEDIUM-6: TLS最低版本可配置为TLS 1.0

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

TLS最小版本可配置为TLS10，允许使用不安全的TLS 1.0协议，存在降级攻击风险

---

### MEDIUM-7: Potential XSS via Safe filter in user dashboard issues template

**[未验证]** | 类型: `xss`

**AI 置信度:** 70%

**漏洞描述:**

The user dashboard issues template uses the Safe filter with user-controlled data including poster names and time strings. The .Poster.DisplayName and .Poster.Name values are rendered with Safe, bypassing HTML escaping.

**漏洞代码:**

```text
{{$.i18n.Tr "repo.issues.opened_by" $timeStr .Poster.HomeURLPath .Poster.Name | Safe}}
```

**修复建议:**

Apply Sanitize filter to user-controlled data before using Safe, or remove the Safe filter entirely.

---

## 低危 (Low) 漏洞

### LOW-1: 备份功能中目录路径由调用者控制

**[未验证]** | 类型: `other`

**AI 置信度:** 70%

**漏洞描述:**

在 internal/db/backup.go 中，DumpDatabase 和 ImportDatabase 函数接受 dirPath 参数并直接用于文件操作。如果 dirPath 来自用户输入且未经过充分验证，可能导致路径遍历攻击。不过当前实现中 dirPath 来自管理员操作，风险较低。

**漏洞代码:**

```text
func DumpDatabase(ctx context.Context, db *gorm.DB, dirPath string, verbose bool) error {
    err := os.MkdirAll(dirPath, os.ModePerm)
    ...
    tableFile := filepath.Join(dirPath, tableName+".json")
    f, err := os.Create(tableFile)
```

**修复建议:**

添加路径验证，确保 dirPath 在预期的备份目录范围内。使用 filepath.Clean 和 filepath.Abs 规范化路径，并检查路径是否包含 '..' 遍历序列。

---

### LOW-2: SSH密钥测试路径使用系统临时目录

**[未验证]** | 类型: `other`

**AI 置信度:** 70%

**漏洞描述:**

在 internal/conf/conf.go:120 中，SSH.KeyTestPath 被设置为 os.TempDir()，这是一个全局可写的临时目录。如果攻击者能够访问该目录，可能干扰SSH密钥验证过程或进行符号链接攻击。

**漏洞代码:**

```text
SSH.KeyTestPath = os.TempDir()
```

**修复建议:**

使用专用目录（如 <GOGS_HOME>/ssh/keytest）替代系统临时目录，并设置严格的权限控制（如 0700）。

---

## 修复优先级建议

基于已发现的漏洞，我们建议按以下优先级进行修复：

1. **高优先级:** 在 1 周内修复 7 个高危漏洞
2. **中优先级:** 在 2-4 周内修复 7 个中危漏洞
3. **低优先级:** 在日常维护中处理 2 个低危漏洞

---

*本报告由 DeepAudit - AI 驱动的安全分析系统生成*
