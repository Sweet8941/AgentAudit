# DeepAudit 安全审计报告

---

## 报告信息

| 属性 | 内容 |
|----------|-------|
| **项目名称** | Gogs-0.13.4-patched |
| **任务 ID** | `da4b98de...` |
| **生成时间** | 2026-07-16 14:08:44 |
| **任务状态** | COMPLETED |
| **耗时** | 8.1 分钟 |

## 执行摘要

**安全评分: 0/100** [未通过]
*严重 - 需要立即进行修复*

### 漏洞发现概览

| 严重程度 | 数量 | 已验证 |
|----------|-------|----------|
| **高危 (HIGH)** | 4 | 0 |
| **中危 (MEDIUM)** | 4 | 0 |
| **低危 (LOW)** | 3 | 0 |
| **总计** | 11 | 0 |

### 审计指标

- **分析文件数:** 2377 / 2377
- **Agent 迭代次数:** 77
- **工具调用次数:** 127
- **Token 消耗:** 2,986,372

## 高危 (High) 漏洞

### HIGH-1: internal/cmd/serv.go:260-262 - 使用exec.Command执行git命令，verbs和repoFullName可能受用户控制

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 60%

**漏洞描述:**

internal/cmd/serv.go:260-262 - 使用exec.Command执行git命令，verbs和repoFullName可能受用户控制

---

### HIGH-2: internal/route/repo/http.go:299 - gitCommand函数执行git命令

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 60%

**漏洞描述:**

internal/route/repo/http.go:299 - gitCommand函数执行git命令

---

### HIGH-3: internal/cmd/hook.go:262-264 - 使用exec.Command执行post-receive钩子

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 60%

**漏洞描述:**

internal/cmd/hook.go:262-264 - 使用exec.Command执行post-receive钩子

---

### HIGH-4: SSH Git命令参数注入 - serv.go

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

在 internal/cmd/serv.go:260 中，`verbs` 变量来自 `strings.Split(verb, " ")`，而 `verb` 来自 `parseSSHCmd(sshCmd)` 函数（第155行），该函数解析 `SSH_ORIGINAL_COMMAND` 环境变量。虽然 `allowedCommands` 映射限制了 verb 必须是 `git-upload-pack`、`git-upload-archive` 或 `git-receive-pack`，但第258行 `verbs := strings.Split(verb, " ")` 将 verb 按空格分割后，第260行 `exec.Command(verbs[0], verbs[1], repoFullName)` 直接使用分割后的参数。如果攻击者能够控制 SSH_ORIGINAL_COMMAND 并绕过 parseSSHCmd 的简单分割逻辑，可能注入额外的命令参数。

**漏洞代码:**

```text
verbs := strings.Split(verb, " ")
if len(verbs) == 2 {
    gitCmd = exec.Command(verbs[0], verbs[1], repoFullName)
} else {
    gitCmd = exec.Command(verb, repoFullName)
}
```

**修复建议:**

使用白名单验证 verb 参数，不要依赖简单的字符串分割。建议使用 allowedCommands 映射进行严格匹配，而不是分割后执行。

---

## 中危 (Medium) 漏洞

### MEDIUM-1: SSH服务将SSH_ORIGINAL_COMMAND作为环境变量传递给子进程

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

在internal/ssh/ssh.go中，SSH会话接收到的命令通过cleanCommand()处理后，作为SSH_ORIGINAL_COMMAND环境变量传递给子进程。虽然命令参数本身是硬编码的（serv、key-ID、--config），但SSH_ORIGINAL_COMMAND环境变量可能被子进程中的Git钩子或其他组件使用，如果这些组件信任该环境变量而未进行充分验证，可能导致命令注入。

**漏洞代码:**

```text
cmd := exec.Command(conf.AppPath(), args...)
cmd.Env = append(os.Environ(), "SSH_ORIGINAL_COMMAND="+cmdName)
```

**修复建议:**

1. 对SSH_ORIGINAL_COMMAND进行更严格的清理和验证
2. 考虑使用白名单机制限制允许的Git命令
3. 在子进程中使用该环境变量前进行二次验证

---

### MEDIUM-2: Git钩子路径命令执行 - hook.go 多个钩子函数

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

在 internal/cmd/hook.go 中，多个钩子函数（pre-receive:146, update:180, post-receive:264）使用 `exec.Command(customHooksPath)` 执行自定义钩子脚本。`customHooksPath` 来自 `filepath.Join(os.Getenv(db.ENV_REPO_CUSTOM_HOOKS_PATH), hookName)`，而 `ENV_REPO_CUSTOM_HOOKS_PATH` 在 `internal/db/repo_editor.go:64` 中被设置为 `filepath.Join(opts.RepoPath, "custom_hooks")`。`opts.RepoPath` 来自 `repo.RepoPath()` 方法，该方法基于数据库中的仓库路径。虽然路径来自数据库而非直接用户输入，但如果存在仓库创建/重命名功能中的路径遍历漏洞，攻击者可能控制钩子执行路径。

**漏洞代码:**

```text
hookCmd = exec.Command(customHooksPath)
hookCmd.Dir = db.RepoPath(os.Getenv(db.ENV_REPO_OWNER_NAME), os.Getenv(db.ENV_REPO_NAME))
```

**修复建议:**

确保仓库路径在创建和重命名时经过严格的路径清理。考虑对 customHooksPath 进行额外的路径验证，确保其在预期的仓库目录内。

---

### MEDIUM-3: 备份恢复功能中的SQL注入 - Restore方法

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 50%

**漏洞描述:**

在 internal/db/backup.go:254-281 中，`Restorer.Restore` 方法使用 `fmt.Sprintf` 拼接多个SQL语句，包括序列检查、序列重置、外键添加和索引创建。所有表名、序列名、约束名、列名都来自 `r.backupData`，该数据从备份文件解析。如果攻击者能够创建恶意的备份文件，可以注入任意SQL语句。

**漏洞代码:**

```text
checkSQL := fmt.Sprintf("SELECT COUNT(*) FROM information_schema.sequences WHERE sequence_name = '%s'", seqName)
setvalSQL := fmt.Sprintf("SELECT setval('%s', COALESCE((SELECT MAX(id) FROM \"%s\"), 1))", seqName, tableName)
addFKSQL := fmt.Sprintf("ALTER TABLE \"%s\" ADD CONSTRAINT \"%s\" FOREIGN KEY (\"%s\") REFERENCES \"%s\"(\"%s\")", ...)
```

**修复建议:**

对所有来自备份文件的标识符进行严格的输入验证。使用白名单验证表名、列名等数据库标识符。

---

### MEDIUM-4: Git HTTP后端路径遍历防护分析

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 50%

**漏洞描述:**

在 internal/route/repo/http.go:414-419 中，实现了路径遍历防护：使用 `pathutil.Clean(m[1])` 清理路径，并验证清理后的路径是否与原始路径一致。`pathutil.Clean` 函数（pathutil.go:17-19）使用 `path.Clean` 和字符串处理来防止路径遍历。但 `getGitRepoPath` 函数（第380-391行）将清理后的路径与 `conf.Repository.Root` 拼接，如果 `conf.Repository.Root` 配置不当，仍可能存在风险。

**漏洞代码:**

```text
cleaned := pathutil.Clean(m[1])
if m[1] != "/"+cleaned {
    c.Error(http.StatusBadRequest, "Request path contains suspicious characters")
    return
}
dir, err := getGitRepoPath(cleaned)
```

**修复建议:**

路径遍历防护实现良好，但建议额外验证最终路径是否在预期的根目录内，使用 filepath.Abs 和 strings.HasPrefix 进行双重检查。

---

## 低危 (Low) 漏洞

### LOW-1: Git钩子HTTP请求 - hook.go post-receive

**[未验证]** | 类型: `ssrf`

**AI 置信度:** 50%

**漏洞描述:**

在 internal/cmd/hook.go:241-244 中，`runHookPostReceive` 函数向 `conf.Server.LocalRootURL` 发送HTTP请求触发任务。URL中包含 `secret` 参数（来自 `os.Getenv(db.ENV_REPO_OWNER_SALT_MD5)`）和 `pusher` 参数。虽然 `LocalRootURL` 是配置项，但如果配置为外部URL，可能导致SSRF。同时，`InsecureSkipVerify: true` 禁用了TLS证书验证。

**漏洞代码:**

```text
resp, err := httplib.Get(reqURL).
    SetTLSClientConfig(&tls.Config{
        InsecureSkipVerify: true,
    }).Response()
```

**修复建议:**

移除 `InsecureSkipVerify: true`，使用安全的TLS配置。考虑添加对 `LocalRootURL` 的验证，确保不会向外部URL发送请求。

---

### LOW-2: Safe模板函数直接将字符串标记为安全HTML

**[未验证]** | 类型: `xss`

**AI 置信度:** 50%

**漏洞描述:**

在internal/template/template.go中，Safe()函数直接将输入字符串转换为template.HTML类型，绕过Go模板的自动HTML转义。该函数在多个模板中使用（如install.tmpl、issue/view_content.tmpl等），虽然当前使用场景主要是渲染国际化字符串（.i18n.Tr），但如果未来在用户输入上使用Safe函数，将导致XSS漏洞。

**漏洞代码:**

```text
func Safe(raw string) template.HTML {
    return template.HTML(raw)
}
```

**修复建议:**

1. 限制Safe函数的使用范围，仅用于已知安全的场景
2. 考虑使用Str2HTML（内部调用markup.Sanitize）替代Safe处理用户输入
3. 添加代码审查规则，禁止在用户输入上使用Safe函数

---

### LOW-3: 进程管理器命令执行 - manager.go

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

在 internal/process/manager.go:84-86 中，`Manager.Start` 方法使用 `exec.Command(cmdName, args...)` 执行命令。但通过搜索发现，`process.NewManager().Start` 在项目中未被调用，`process.NewManager()` 仅用于 `Add` 方法（serv.go:90, http.go:255）。因此该风险在当前版本中不可利用，但作为公共API存在潜在风险。

**漏洞代码:**

```text
func (pm *Manager) Start(cmdName string, args ...string) (*exec.Cmd, error) {
    cmd := exec.Command(cmdName, args...)
    if err := cmd.Start(); err != nil {
        return nil, err
    }
```

**修复建议:**

在 Start 方法中添加命令白名单验证，或将其标记为内部使用并添加安全警告注释。

---

## 修复优先级建议

基于已发现的漏洞，我们建议按以下优先级进行修复：

1. **高优先级:** 在 1 周内修复 4 个高危漏洞
2. **中优先级:** 在 2-4 周内修复 4 个中危漏洞
3. **低优先级:** 在日常维护中处理 3 个低危漏洞

---

*本报告由 DeepAudit - AI 驱动的安全分析系统生成*
