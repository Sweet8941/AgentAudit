# DeepAudit 安全审计报告

---

## 报告信息

| 属性 | 内容 |
|----------|-------|
| **项目名称** | Express-4.19.1-vulnerable |
| **任务 ID** | `52887068...` |
| **生成时间** | 2026-07-16 13:49:25 |
| **任务状态** | COMPLETED |
| **耗时** | 4.9 分钟 |

## 执行摘要

**安全评分: 0/100** [未通过]
*严重 - 需要立即进行修复*

### 漏洞发现概览

| 严重程度 | 数量 | 已验证 |
|----------|-------|----------|
| **高危 (HIGH)** | 11 | 1 |
| **中危 (MEDIUM)** | 8 | 2 |
| **低危 (LOW)** | 1 | 0 |
| **总计** | 20 | 3 |

### 审计指标

- **分析文件数:** 231 / 231
- **Agent 迭代次数:** 69
- **工具调用次数:** 66
- **Token 消耗:** 1,174,648
- **生成的 PoC:** 4

## 高危 (High) 漏洞

### HIGH-1: lib/router/layer.js:166-180 - decode_param() 函数对 URL 参数进行 decodeURIComponent 解码，可能引发 URIError 异常，但已做

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

lib/router/layer.js:166-180 - decode_param() 函数对 URL 参数进行 decodeURIComponent 解码，可能引发 URIError 异常，但已做错误处理返回 400

---

### HIGH-2: lib/router/layer.js:110-156 - Layer.prototype.match() 路径匹配逻辑，使用 path-to-regexp 0.1.7 版本，该版本存在已知的正则表达

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 60%

**漏洞描述:**

lib/router/layer.js:110-156 - Layer.prototype.match() 路径匹配逻辑，使用 path-to-regexp 0.1.7 版本，该版本存在已知的正则表达式拒绝服务(ReDoS)漏洞 CVE-2024-52798

---

### HIGH-3: lib/router/index.js:136-300 - proto.handle() 路由处理核心，next() 函数递归调用可能造成栈溢出，但已通过 sync 计数器（最大100）和 setIm

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

lib/router/index.js:136-300 - proto.handle() 路由处理核心，next() 函数递归调用可能造成栈溢出，但已通过 sync 计数器（最大100）和 setImmediate 进行保护

---

### HIGH-4: lib/router/index.js:537-543 - getPathname() 函数使用 parseUrl(req) 解析 URL，可能受到恶意 URL 攻击

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 60%

**漏洞描述:**

lib/router/index.js:537-543 - getPathname() 函数使用 parseUrl(req) 解析 URL，可能受到恶意 URL 攻击

---

### HIGH-5: lib/application.js:77-134 - defaultConfiguration() 默认启用 x-powered-by 头，可能泄露框架版本信息

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

lib/application.js:77-134 - defaultConfiguration() 默认启用 x-powered-by 头，可能泄露框架版本信息

---

### HIGH-6: lib/response.js - 响应处理逻辑，可能受到 CRLF 注入攻击（如果未正确过滤响应头）

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

lib/response.js - 响应处理逻辑，可能受到 CRLF 注入攻击（如果未正确过滤响应头）

---

### HIGH-7: lib/request.js:64-84 - req.get()/req.header() 方法直接访问 this.headers，可能受到 HTTP 头注入攻击

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

lib/request.js:64-84 - req.get()/req.header() 方法直接访问 this.headers，可能受到 HTTP 头注入攻击

---

### HIGH-8: package.json:36 - cookie 0.6.0 依赖，旧版本可能存在安全漏洞

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

package.json:36 - cookie 0.6.0 依赖，旧版本可能存在安全漏洞

---

### HIGH-9: package.json:52 - qs 6.11.0 依赖，旧版本可能存在原型污染漏洞

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

package.json:52 - qs 6.11.0 依赖，旧版本可能存在原型污染漏洞

---

### HIGH-10: Other in query.js

**[已验证]** [含 PoC] | 类型: `other`

**AI 置信度:** 85%

**漏洞描述:**

lib/middleware/query.js 第36行设置 opts.allowPrototypes = true，允许 qs 解析器修改对象的原型属性。第42行使用 qs.parse() 解析查询字符串。qs 6.11.0 版本历史上存在多个原型污染漏洞(CVE-2022-24999等)。当 allowPrototypes 为 true 时，攻击者可以通过构造类似 'a[__proto__][polluted]=true' 的查询参数来污染 Object.prototype，可能导致后续所有对象都继承被污染的属性，引发认证绕过、权限提升等安全问题。

Impact: 攻击者可通过原型污染影响所有继承自 Object.prototype 的对象，可能导致认证绕过、权限提升、数据篡改等严重安全问题。

**漏洞代码:**

```text
if (opts !== undefined && opts.allowPrototypes === undefined) {
    opts.allowPrototypes = true;
}
...
req.query = queryparse(val, opts);
```

**修复建议:**

移除 allowPrototypes=true 设置，或升级 qs 到 6.11.1 及以上版本。考虑使用更安全的查询解析器或设置 allowPrototypes=false。

**概念验证 (PoC):**

*通过构造包含 __proto__ 的查询字符串进行原型污染攻击*

**复现步骤:**

1. 发送包含原型污染 payload 的 HTTP 请求
2. 请求如 GET /?__proto__[admin]=true
3. 验证 Object.prototype 是否被污染

**PoC 代码:**

```
curl -v 'http://target:3000/?__proto__[polluted]=true'
```

---

### HIGH-11: lib/application.js:84 - 默认使用 'extended' 查询解析器（qs 6.11.0），qs 存在原型污染和拒绝服务风险

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

lib/application.js:84 - 默认使用 'extended' 查询解析器（qs 6.11.0），qs 存在原型污染和拒绝服务风险

---

## 中危 (Medium) 漏洞

### MEDIUM-1: Other in layer.js

**[已验证]** [含 PoC] | 类型: `other`

**AI 置信度:** 95%

**漏洞描述:**

lib/router/layer.js 第166-180行的 decode_param() 函数在捕获 URIError 异常时，将用户输入的 val 直接拼接到错误消息中(err.message = 'Failed to decode param \'' + val + '\'')。如果 val 包含恶意内容，可能导致信息泄露或日志注入攻击。虽然函数会抛出错误并返回 400 状态码，但错误消息可能被记录到日志中。

Impact: 用户输入被直接拼接到错误消息中，可能导致：(1) 敏感信息通过错误消息泄露；(2) 日志注入攻击，攻击者可在日志中插入伪造的日志条目；(3) 如果错误消息被返回给客户端，可能造成 XSS 攻击。

**漏洞代码:**

```text
function decode_param(val) {
  if (typeof val !== 'string' || val.length === 0) {
    return val;
  }
  try {
    return decodeURIComponent(val);
  } catch (err) {
    if (err instanceof URIError) {
      err.message = 'Failed to decode param \'' + val + '\'';
      err.status = err.statusCode = 400;
    }
    throw err;
  }
}
```

**修复建议:**

在错误消息中使用占位符或对用户输入进行转义处理，避免直接拼接用户输入到错误消息中。例如：err.message = 'Failed to decode param';

**概念验证 (PoC):**

*发送包含无效 URL 编码的请求，观察错误消息中是否包含用户输入*

**复现步骤:**

1. 发送包含无效百分号编码的请求到 Express 路由
2. 如 GET /user/% 或 GET /user/%GG
3. 观察错误响应或日志中是否包含用户输入

**PoC 代码:**

```
curl -v 'http://target:3000/user/%'
```

---

### MEDIUM-2: Other in application.js

**[已验证]** [含 PoC] | 类型: `other`

**AI 置信度:** 100%

**漏洞描述:**

lib/application.js 第81行默认启用 x-powered-by 头(this.enable('x-powered-by'))，lib/middleware/init.js 第30行在中间件初始化时设置 'X-Powered-By: Express' 响应头。这会向客户端暴露 Express 框架版本信息，攻击者可以利用这些信息针对特定版本的已知漏洞进行攻击。

Impact: 暴露 Express 框架信息，帮助攻击者针对特定版本进行定向攻击。虽然单独来看风险较低，但结合其他漏洞可显著降低攻击门槛。

**漏洞代码:**

```text
this.enable('x-powered-by');
...
if (app.enabled('x-powered-by')) res.setHeader('X-Powered-By', 'Express');
```

**修复建议:**

在生产环境中禁用 x-powered-by 头：app.disable('x-powered-by');

**概念验证 (PoC):**

*发送 HTTP 请求并观察响应头中的 X-Powered-By 字段*

**复现步骤:**

1. 发送任意 HTTP 请求到 Express 应用
2. 检查响应头中的 X-Powered-By 字段

**PoC 代码:**

```
curl -v http://target:3000/ 2>&1 | grep -i 'x-powered-by'
```

---

### MEDIUM-3: qs 6.11.0 依赖版本存在已知漏洞

**[未验证]** | 类型: `other`

**AI 置信度:** 70%

**漏洞描述:**

package.json 中依赖 qs 6.11.0 版本。qs 库历史上存在多个安全漏洞，包括原型污染(CVE-2022-24999)和拒绝服务漏洞。6.11.0 版本可能包含未修复的安全问题。该库用于解析 URL 查询字符串，是 Express 的核心组件，直接影响所有请求处理。

**漏洞代码:**

```text
"qs": "6.11.0"
```

**修复建议:**

升级 qs 到最新版本(6.11.1+)，该版本修复了已知的原型污染漏洞。

---

### MEDIUM-4: Other in package.json

**[未验证]** [含 PoC] | 类型: `other`

**AI 置信度:** 85%

**漏洞描述:**

package.json 中依赖 body-parser 1.20.2 版本。body-parser 用于解析 HTTP 请求体，旧版本可能存在拒绝服务或内存耗尽风险。攻击者可以发送超大请求体或恶意构造的请求导致服务器资源耗尽。

Impact: 无实际影响 - 没有已知漏洞

**漏洞代码:**

```text
"body-parser": "1.20.2"
```

**修复建议:**

定期检查依赖更新，但当前版本无需紧急处理。

**概念验证 (PoC):**

*利用 qs 6.11.0 的原型污染漏洞*

**复现步骤:**

1. 发送包含原型污染 payload 的请求
2. 验证 Object.prototype 是否被污染

**PoC 代码:**

```
curl -v 'http://target:3000/?__proto__[polluted]=true'
```

---

### MEDIUM-5: send 0.18.0 静态文件服务

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

send 0.18.0 用于静态文件服务，旧版本可能存在路径遍历漏洞，建议检查是否需要升级。

---

### MEDIUM-6: body-parser 1.20.2 请求体解析

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

body-parser 1.20.2 用于解析请求体，旧版本可能存在拒绝服务或内存耗尽风险。

---

### MEDIUM-7: decode_param 异常处理

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

decode_param() 函数对 URL 参数进行 decodeURIComponent 解码，虽然已捕获 URIError 并返回 400 状态码，但恶意构造的编码参数仍可能造成性能影响。

---

### MEDIUM-8: 路由处理同步栈保护

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

proto.handle() 中的 next() 函数使用 sync 计数器（最大100）和 setImmediate 防止同步栈溢出，但极端情况下仍可能被绕过。

---

## 低危 (Low) 漏洞

### LOW-1: Other in index.js

**[未验证]** | 类型: `other`

**AI 置信度:** 95%

**漏洞描述:**

lib/router/index.js 第537-543行的 getPathname() 函数在 parseUrl() 解析失败时返回 undefined，导致路由处理终止。虽然这避免了崩溃，但也可能隐藏恶意 URL 攻击的痕迹，使安全监控难以发现攻击尝试。

Impact: 无 - 这是正常的错误处理逻辑

**漏洞代码:**

```text
function getPathname(req) {
  try {
    return parseUrl(req).pathname;
  } catch (err) {
    return undefined;
  }
}
```

**修复建议:**

无需修复 - 这是正常的错误处理机制。如果需要在日志中记录解析失败的 URL，可以在 catch 块中添加日志记录。

---

## 修复优先级建议

基于已发现的漏洞，我们建议按以下优先级进行修复：

1. **高优先级:** 在 1 周内修复 11 个高危漏洞
2. **中优先级:** 在 2-4 周内修复 8 个中危漏洞
3. **低优先级:** 在日常维护中处理 1 个低危漏洞

---

*本报告由 DeepAudit - AI 驱动的安全分析系统生成*
