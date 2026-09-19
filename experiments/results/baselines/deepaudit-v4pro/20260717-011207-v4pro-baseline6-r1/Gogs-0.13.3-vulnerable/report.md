# DeepAudit 安全审计报告

---

## 报告信息

| 属性 | 内容 |
|----------|-------|
| **项目名称** | Gogs-0.13.3-vulnerable |
| **任务 ID** | `ae324e35...` |
| **生成时间** | 2026-07-16 18:55:21 |
| **任务状态** | COMPLETED |
| **耗时** | 11.0 分钟 |

## 执行摘要

**安全评分: 0/100** [未通过]
*严重 - 需要立即进行修复*

### 漏洞发现概览

| 严重程度 | 数量 | 已验证 |
|----------|-------|----------|
| **高危 (HIGH)** | 11 | 0 |
| **中危 (MEDIUM)** | 5 | 0 |
| **总计** | 16 | 0 |

### 审计指标

- **分析文件数:** 2377 / 2377
- **Agent 迭代次数:** 75
- **工具调用次数:** 70
- **Token 消耗:** 1,392,831

## 高危 (High) 漏洞

### HIGH-1: internal/db/webhook.go - Webhook 发送：向外部 URL 发送 HTTP 请求，需验证 SSRF 防护和内网地址过滤

**[未验证]** | 类型: `ssrf`

**AI 置信度:** 50%

**漏洞描述:**

internal/db/webhook.go - Webhook 发送：向外部 URL 发送 HTTP 请求，需验证 SSRF 防护和内网地址过滤

---

### HIGH-2: internal/cmd/web.go:222-224 - SSH 密钥管理：POST /user/settings/ssh，需验证密钥格式校验防止命令注入

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

internal/cmd/web.go:222-224 - SSH 密钥管理：POST /user/settings/ssh，需验证密钥格式校验防止命令注入

---

### HIGH-3: internal/db/mirror.go - 镜像仓库同步：涉及远程 Git 操作，需检查 fetch/clone 命令参数注入

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 60%

**漏洞描述:**

internal/db/mirror.go - 镜像仓库同步：涉及远程 Git 操作，需检查 fetch/clone 命令参数注入

---

### HIGH-4: internal/db/webhook.go - Webhook 发送：向外部 URL 发送 HTTP 请求，需验证 SSRF 防护和内网地址过滤

**[未验证]** | 类型: `ssrf`

**AI 置信度:** 60%

**漏洞描述:**

internal/db/webhook.go - Webhook 发送：向外部 URL 发送 HTTP 请求，需验证 SSRF 防护和内网地址过滤

---

### HIGH-5: internal/db/mirror.go - 镜像仓库同步：涉及远程 Git 操作，需检查 fetch/clone 命令参数注入

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

internal/db/mirror.go - 镜像仓库同步：涉及远程 Git 操作，需检查 fetch/clone 命令参数注入

---

### HIGH-6: internal/route/repo/http.go:299 - gitCommand() 辅助函数：同样使用 exec.Command 执行 Git 命令，args 参数来自正则匹配的路径

**[未验证]** | 类型: `command_injection`

**AI 置信度:** 50%

**漏洞描述:**

internal/route/repo/http.go:299 - gitCommand() 辅助函数：同样使用 exec.Command 执行 Git 命令，args 参数来自正则匹配的路径

---

### HIGH-7: internal/route/repo/http.go:414-419 - 路径遍历防护：pathutil.Clean(m[1]) 检查，注释标注 '🚨 SECURITY'，需要深入验证 Clean 

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 50%

**漏洞描述:**

internal/route/repo/http.go:414-419 - 路径遍历防护：pathutil.Clean(m[1]) 检查，注释标注 '🚨 SECURITY'，需要深入验证 Clean 实现是否足够

---

### HIGH-8: internal/route/repo/http.go:237-278 - serviceRPC()：Git RPC 服务处理，Stdin 接收用户数据，需要验证输入大小限制和资源耗尽风险

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

internal/route/repo/http.go:237-278 - serviceRPC()：Git RPC 服务处理，Stdin 接收用户数据，需要验证输入大小限制和资源耗尽风险

---

### HIGH-9: internal/route/repo/repo.go:162-231 - MigratePost：接收用户提供的远程仓库 URL，调用 db.MigrateRepository，可能存在 SSRF 

**[未验证]** | 类型: `ssrf`

**AI 置信度:** 50%

**漏洞描述:**

internal/route/repo/repo.go:162-231 - MigratePost：接收用户提供的远程仓库 URL，调用 db.MigrateRepository，可能存在 SSRF 风险（已发现 IsBlockedLocalAddress 检查）

---

### HIGH-10: internal/cmd/web.go:686-695 - robots.txt 服务：http.ServeFile(w, r, filepath.Join(conf.CustomDir(), "ro

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 50%

**漏洞描述:**

internal/cmd/web.go:686-695 - robots.txt 服务：http.ServeFile(w, r, filepath.Join(conf.CustomDir(), "robots.txt"))，如果 CustomDir 可控则存在路径泄露

---

### HIGH-11: internal/cmd/web.go:205-206 - 用户注册：POST /user/sign_up，需检查验证码和 form.Register 校验是否充分

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

internal/cmd/web.go:205-206 - 用户注册：POST /user/sign_up，需检查验证码和 form.Register 校验是否充分

---

## 中危 (Medium) 漏洞

### MEDIUM-1: 附件下载 - 通过 UUID 读取任意文件的风险

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

GET /attachments/:uuid 端点从数据库查询附件记录后，直接使用 attach.LocalPath() 打开文件并返回给客户端。未对 LocalPath 做路径遍历校验。如果攻击者能够创建或修改附件记录（通过上传接口或数据库注入），使其 LocalPath 指向 /etc/passwd 等敏感文件，可实现任意文件读取。

---

### MEDIUM-2: 仓库迁移 - 远程地址 SSRF 风险

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

MigratePost 处理函数接收用户提供的远程仓库地址，通过 f.ParseRemoteAddr(c.User) 解析。虽然代码中有 IsBlockedLocalAddress 检查（line 188），但需要验证该检查是否覆盖所有内网地址范围（如 127.0.0.0/8、10.0.0.0/8、172.16.0.0/12、192.168.0.0/16、IPv6 loopback 等），以及是否对 DNS rebinding 攻击有防护。

---

### MEDIUM-3: Git HTTP 路径遍历防护 - 依赖 pathutil.Clean 的正确性

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

HTTP() 函数使用 pathutil.Clean(m[1]) 清理路径，并与原始值比对来检测路径遍历尝试。注释标注 '🚨 SECURITY' 表明开发者意识到此风险。需要验证 pathutil.Clean 的实现是否正确处理了 ../、..\、编码的 %2e%2e/ 等变体，以及 Windows 上的反斜杠路径分隔符。

---

### MEDIUM-4: Git RPC 服务 - 缺少请求体大小限制

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

serviceRPC() 函数将 h.r.Body 直接传递给 Git 命令的 Stdin，未设置任何大小限制或超时。攻击者可以发送超大 payload 导致内存耗尽（DoS），或通过慢速发送数据占用连接资源（Slowloris 变体）。需要检查是否有全局请求体大小限制。

---

### MEDIUM-5: robots.txt 服务 - 潜在路径泄露

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

robots.txt 端点使用 http.ServeFile 从 conf.CustomDir() 路径提供文件。如果 CustomDir 配置受用户输入影响，或 ServeFile 存在路径遍历漏洞，可能泄露自定义目录中的其他文件。

---

## 修复优先级建议

基于已发现的漏洞，我们建议按以下优先级进行修复：

1. **高优先级:** 在 1 周内修复 11 个高危漏洞
2. **中优先级:** 在 2-4 周内修复 5 个中危漏洞

---

*本报告由 DeepAudit - AI 驱动的安全分析系统生成*
