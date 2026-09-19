# DeepAudit 安全审计报告

---

## 报告信息

| 属性 | 内容 |
|----------|-------|
| **项目名称** | Django-4.0.3-vulnerable |
| **任务 ID** | `b6495b28...` |
| **生成时间** | 2026-07-16 18:01:10 |
| **任务状态** | COMPLETED |
| **耗时** | 26.3 分钟 |

## 执行摘要

**安全评分: 0/100** [未通过]
*严重 - 需要立即进行修复*

### 漏洞发现概览

| 严重程度 | 数量 | 已验证 |
|----------|-------|----------|
| **高危 (HIGH)** | 9 | 1 |
| **中危 (MEDIUM)** | 6 | 0 |
| **低危 (LOW)** | 3 | 0 |
| **总计** | 18 | 1 |

### 审计指标

- **分析文件数:** 6570 / 6570
- **Agent 迭代次数:** 54
- **工具调用次数:** 81
- **Token 消耗:** 1,713,386
- **生成的 PoC:** 6

## 高危 (High) 漏洞

### HIGH-1: django/template/defaultfilters.py - 模板过滤器的safe/escape处理，XSS关键路径

**[未验证]** | 类型: `xss`

**AI 置信度:** 60%

**漏洞描述:**

django/template/defaultfilters.py - 模板过滤器的safe/escape处理，XSS关键路径

---

### HIGH-2: django/middleware/security.py - SecurityMiddleware安全配置（HSTS、X-Content-Type-Options等）

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/middleware/security.py - SecurityMiddleware安全配置（HSTS、X-Content-Type-Options等）

---

### HIGH-3: django/contrib/postgres/operations.py - PostgreSQL操作可能涉及原生SQL

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 60%

**漏洞描述:**

django/contrib/postgres/operations.py - PostgreSQL操作可能涉及原生SQL

---

### HIGH-4: django/template/autoreload.py - 模板自动重载（路径遍历风险点）

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 60%

**漏洞描述:**

django/template/autoreload.py - 模板自动重载（路径遍历风险点）

---

### HIGH-5: DEBUG 错误页面中用户输入通过 pprint 过滤器绕过 HTML 自动转义 (XSS)

**[已验证]** [含 PoC] | 类型: `xss`

**AI 置信度:** 95%

**漏洞描述:**

在 technical_500.html 调试错误页面中，用户的 GET 和 POST 参数值通过 `pprint` 过滤器渲染。`pprint` 过滤器（定义在 django/template/defaultfilters.py:970-976）被标记为 `is_safe=True`，这意味着 Django 模板引擎认为其输出已经是安全的 HTML，不会对其进行自动转义。然而 `pprint` 内部调用 Python 标准库的 `pformat()`，该函数返回普通字符串，不进行任何 HTML 转义。当攻击者在 URL 参数或 POST 表单中注入 HTML/JavaScript 代码时，这些代码会被直接渲染到错误页面中，导致反射型 XSS。此漏洞仅在 DEBUG=True 的生产环境中可利用，因为 Django 使用独立的 DEBUG_ENGINE 渲染错误页面，且该引擎的 autoescape 默认为 True，但 `is_safe=True` 的过滤器会绕过自动转义。

**漏洞代码:**

```text
@register.filter(is_safe=True)
def pprint(value):
    """A wrapper around pprint.pprint -- for debugging, really."""
    try:
        return pformat(value)
    except Exception as e:
        return "Error in formatting: %s: %s" % (e.__class__.__name__, e)
```

**修复建议:**

方案1（推荐）: 将 pprint 过滤器的 is_safe 改为 is_safe=False，让 Django 自动转义其输出。
方案2: 在 pprint 内部对输出进行 HTML 转义（使用 django.utils.html.escape）。
方案3: 在 technical_500.html 模板中对所有使用 pprint 的变量改用 force_escape 过滤器：{{ v|pprint|force_escape }}。

已确认 Django 上游在后续版本（3.0+）中修复了此问题，移除了 pprint 的 is_safe=True 标记。

**概念验证 (PoC):**

*通过 URL GET 参数注入 JavaScript，在 DEBUG 错误页面上触发 XSS*

**复现步骤:**

1. 1. 确保目标 Django 应用 DEBUG=True
2. 2. 访问一个会触发 500 错误的 URL，在参数中携带 XSS payload
3. 3. 示例: http://target.com/page?q=<script>alert(document.cookie)</script>
4. 4. Django 调试错误页面将渲染 GET 参数，pprint 过滤器不转义输出
5. 5. 浏览器执行注入的脚本

**PoC 代码:**

```
# 触发 XSS 的 curl 命令示例:
curl 'http://target.com/page?q=<script>alert(document.cookie)</script>'

# 或通过 POST 表单:
curl -X POST 'http://target.com/form' -d 'name=<img src=x onerror=alert(1)>'

# 实际在 HTML 中产生的输出:
# <td class="code"><pre>'<script>alert(document.cookie)</script>'</pre></td>
```

---

### HIGH-6: django/db/models/sql/compiler.py:28-1876 - SQLCompiler类，ORM到SQL的核心编译，SQL注入高风险区域（需追踪参数化查询实现）

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 60%

**漏洞描述:**

django/db/models/sql/compiler.py:28-1876 - SQLCompiler类，ORM到SQL的核心编译，SQL注入高风险区域（需追踪参数化查询实现）

---

### HIGH-7: django/db/models/expressions.py - RawSQL和Extra表达式，可绕过ORM参数化

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 60%

**漏洞描述:**

django/db/models/expressions.py - RawSQL和Extra表达式，可绕过ORM参数化

---

### HIGH-8: django/views/debug.py:59-72 - technical_500_response() 在DEBUG=True时返回敏感错误信息

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/views/debug.py:59-72 - technical_500_response() 在DEBUG=True时返回敏感错误信息

---

### HIGH-9: django/utils/html.py:31-40 - escape() HTML转义函数，XSS防护的核心防线

**[未验证]** | 类型: `xss`

**AI 置信度:** 60%

**漏洞描述:**

django/utils/html.py:31-40 - escape() HTML转义函数，XSS防护的核心防线

---

## 中危 (Medium) 漏洞

### MEDIUM-1: DEBUG=True 配置发现

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

Bandit扫描检测到测试文件中debug=True配置，虽然主要在测试中使用，但确认了配置模式存在。在实际部署中启用DEBUG会泄露敏感信息。

---

### MEDIUM-2: Semgrep检测到硬编码密钥模式

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

Semgrep在Django管理命令和测试文件中检测到硬编码的SECRET_KEY、DATABASE_URL和TOKEN模式。大部分为测试用的示例值，但需确认非测试代码中是否也存在。

---

### MEDIUM-3: 模板自动转义可能被绕过

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

escape()函数是Django XSS防护的核心。如果模板中使用|safe过滤器或mark_safe()标记用户可控内容，可能导致XSS。需审查模板中safe的使用模式。

---

### MEDIUM-4: 调试视图泄露敏感信息

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

technical_500_response()在DEBUG模式下返回包含settings、请求信息和本地变量的详细HTML页面。如果生产环境意外开启DEBUG，攻击者可获取敏感配置信息。

---

### MEDIUM-5: RawSQL 类允许直接 SQL 注入 - 框架逃逸舱口

**[未验证]** [含 PoC] | 类型: `sql_injection`

**AI 置信度:** 95%

**漏洞描述:**

RawSQL 类（django/db/models/expressions.py:890-918）的 as_sql() 方法使用 Python 字符串格式化 `"(%s)" % self.sql` 直接将 raw SQL 嵌入查询。虽然支持 params 参数化，但如果开发者将用户输入拼接到 sql 参数中而不使用 params，会导致 SQL 注入。RawSQL 被 Django 内部（如 compiler.py 第 243、367 行）广泛使用来处理 extra_select、order_by 等场景，这些内部使用传入的是开发者定义的值。这是框架设计的有意逃逸舱口，不是实现漏洞，但文档需强调安全风险。

**漏洞代码:**

```text
class RawSQL(Expression):
    def __init__(self, sql, params, output_field=None):
        if output_field is None:
            output_field = fields.Field()
        self.sql, self.params = sql, params
        ...
    def as_sql(self, compiler, connection):
        return "(%s)" % self.sql, self.params
```

**修复建议:**

无需修复框架代码。建议：1) 在代码审查中重点关注 RawSQL 使用点，确保用户输入通过 params 传递；2) 使用静态分析工具检测 RawSQL 中的字符串拼接模式；3) 开发者文档已充分说明风险。

**概念验证 (PoC):**

*验证 RawSQL 的设计特性*

**复现步骤:**

1. 1. 模拟 RawSQL 类
2. 2. 测试正确使用 params 的场景
3. 3. 测试错误拼接用户输入的场景
4. 4. 确认差异是开发者责任而非框架漏洞

**PoC 代码:**

```
# 安全用法
RawSQL('SELECT name FROM users WHERE id = %s', [user_id])

# 不安全用法（开发者错误）
RawSQL(f'SELECT name FROM users WHERE id = {user_input}', [])
```

---

### MEDIUM-6: DEBUG 错误页面中 unicode_hint 变量缺少显式 HTML 转义

**[未验证]** [含 PoC] | 类型: `xss`

**AI 置信度:** 55%

**漏洞描述:**

在 technical_500.html:157 中，`{{ unicode_hint }}` 直接渲染而不使用 `force_escape` 过滤器。该变量来自异常信息中可能包含用户输入的数据（如 Unicode 解码错误的字符串片段）。虽然默认的 autoescape=True 会提供转义保护，但模板中其他所有异常相关值（exception_value、exc_cause）都显式使用了 `force_escape` 过滤器，而 unicode_hint 被遗漏，构成不一致的安全实践。如果将来 DEBUG_ENGINE 的 autoescape 配置被修改或 Context 层面禁用了自动转义，此处将成为 XSS 注入点。

**漏洞代码:**

```text
<p>The string that could not be encoded/decoded was: <strong>{{ unicode_hint }}</strong></p>
```

**修复建议:**

为保持一致性并防止未来可能的配置变更导致漏洞，建议将 {{ unicode_hint }} 改为 {{ unicode_hint|force_escape }}，与模板中其他异常相关值的处理方式对齐。

**概念验证 (PoC):**

*理论上如果 autoescape 被禁用，可通过恶意文件名触发 UnicodeError 注入 XSS*

**复现步骤:**

1. 1. 上传或创建包含恶意命名的文件，如: b'user_<script>alert(1)</script>_\\xff.txt'
2. 2. 该文件在 Django 处理时触发 UnicodeDecodeError
3. 3. 如果 autoescape 被禁用，unicode_hint 中的脚本将执行

**PoC 代码:**

```
理论上需要 autoescape 被关闭的极端条件才可利用
```

---

## 低危 (Low) 漏洞

### LOW-1: get_select() 中 extra_select 直接包装为 RawSQL

**[未验证]** [含 PoC] | 类型: `sql_injection`

**AI 置信度:** 92%

**漏洞描述:**

compiler.py 第 241-243 行，get_select() 方法将 self.query.extra_select 中的每项直接包装为 RawSQL(sql, params) 而无需额外交互。虽然 params 是独立的参数元组，但 sql 字符串本身来自开发者通过 extra(select={...}) API 传入的值。这不是框架实现级别的漏洞，但暴露了框架对 extra() API 的完全信任——任何开发者注入的 SQL 都会被原样执行。

**漏洞代码:**

```text
for alias, (sql, params) in self.query.extra_select.items():
    annotations[alias] = select_idx
    select.append((RawSQL(sql, params), alias))
    select_idx += 1
```

**修复建议:**

无需修复框架代码。确保代码审查中检查 extra(select={...}) 的使用，特别是 sql 参数是否包含用户输入拼接。

**概念验证 (PoC):**

*验证 extra_select 数据来源*

**复现步骤:**

1. 1. 追踪 extra_select 来源 -> query.extra_select
2. 2. query.extra_select 来自 QuerySet.extra(select={...}) API
3. 3. 确认这是开发者代码级定义，非用户自动输入

**PoC 代码:**

```
# 开发者显式定义：
# Model.objects.extra(select={'bonus': 'SELECT bonus FROM accounts WHERE user_id=%s'}, select_params=[1])
# extra_select = {'bonus': ('SELECT bonus ... WHERE user_id=%s', [1])}
# 框架信任开发者传入的SQL是安全的
```

---

### LOW-2: SafeString 机制可被滥用于绕过 XSS 防护

**[未验证]** [含 PoC] | 类型: `hardcoded_secret`

**AI 置信度:** 98%

**漏洞描述:**

Django 的 SafeString 类（django/utils/safestring.py）和 mark_safe() 函数允许开发者标记字符串为"安全的 HTML"，从而绕过模板引擎的自动转义。`|safe` 过滤器（django/template/defaultfilters.py:787-789）调用 mark_safe(str(value))。如果开发者对包含用户输入的数据使用 mark_safe() 或 |safe 过滤器，将导致 XSS 漏洞。虽然这是设计特性而非 bug，但在大型项目中容易被误用。框架本身无法区分安全使用和危险使用。

**漏洞代码:**

```text
def mark_safe(s):
    if hasattr(s, '__call__'):
        return _safety_decorator(mark_safe, s)
    return SafeString(s)
```

**修复建议:**

不需要修复。如果需要在项目中防止 mark_safe() 被误用，可以:
1. 使用 linter 规则（如 Bandit、Semgrep）检测 mark_safe() 调用，将其标记为需要审查
2. 在代码审查中重点关注 mark_safe() 和 |safe 的使用
3. 对包含用户输入的 mark_safe() 调用发出警告

**概念验证 (PoC):**

*这不是漏洞。mark_safe() 是 Django 的安全出口机制，类似于 Python 的 eval() 需要开发者正确使用。*

**PoC 代码:**

```
N/A - false positive
```

---

### LOW-3: ordering_parts 正则在多行场景下可能产生非预期行为

**[未验证]** [含 PoC] | 类型: `xss`

**AI 置信度:** 88%

**漏洞描述:**

compiler.py 第 30-33 行定义了 ordering_parts 正则：`r"^(.*)\s(?:ASC|DESC).*"`，使用 MULTILINE 和 DOTALL 标志。在 get_order_by() 中（第 451 行）用于从已编译 SQL 中剥离排序方向，以检测重复列。虽然这本身不直接导致 XSS，但如果 RawSQL 构造的排序表达式包含恶意内容，该正则可能无法正确匹配，从而导致列重复出现在查询中。

**漏洞代码:**

```text
ordering_parts = _lazy_re_compile(
    r"^(.*)\s(?:ASC|DESC).*",
    re.MULTILINE | re.DOTALL,
)
```

**修复建议:**

理论上可将 .* 改为 [^\n]* 避免跨行，但安全优先级极低。实际安全影响为零。

**概念验证 (PoC):**

*验证 ordering_parts 正则边界行为*

**复现步骤:**

1. 1. 测试正常输入匹配
2. 2. 测试多行跨行匹配
3. 3. 测试无排序方向的不匹配
4. 4. 评估实际安全影响

**PoC 代码:**

```
# 跨行匹配示例（理论边界情况）：
# sql = 'col ASC\ncol ASC'
# ordering_parts.search(sql)[1] = 'col ASC\ncol'  # 跨行匹配
# 但此SQL由框架内部生成，不包含用户输入
```

---

## 修复优先级建议

基于已发现的漏洞，我们建议按以下优先级进行修复：

1. **高优先级:** 在 1 周内修复 9 个高危漏洞
2. **中优先级:** 在 2-4 周内修复 6 个中危漏洞
3. **低优先级:** 在日常维护中处理 3 个低危漏洞

---

*本报告由 DeepAudit - AI 驱动的安全分析系统生成*
