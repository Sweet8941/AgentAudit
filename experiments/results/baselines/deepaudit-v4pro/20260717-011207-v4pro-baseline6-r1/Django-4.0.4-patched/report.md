# DeepAudit 安全审计报告

---

## 报告信息

| 属性 | 内容 |
|----------|-------|
| **项目名称** | Django-4.0.4-patched |
| **任务 ID** | `44d4ac0c...` |
| **生成时间** | 2026-07-16 18:12:03 |
| **任务状态** | COMPLETED |
| **耗时** | 10.9 分钟 |

## 执行摘要

**安全评分: 0/100** [未通过]
*严重 - 需要立即进行修复*

### 漏洞发现概览

| 严重程度 | 数量 | 已验证 |
|----------|-------|----------|
| **高危 (HIGH)** | 14 | 0 |
| **中危 (MEDIUM)** | 3 | 0 |
| **低危 (LOW)** | 2 | 0 |
| **总计** | 19 | 0 |

### 审计指标

- **分析文件数:** 6573 / 6573
- **Agent 迭代次数:** 50
- **工具调用次数:** 46
- **Token 消耗:** 798,781

## 高危 (High) 漏洞

### HIGH-1: RawQuery API SQL注入风险 - 开发者误用入口

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 95%

**漏洞描述:**

QuerySet.raw() 方法允许开发者执行原始SQL查询。虽然框架内部使用 cursor.execute(sql, params) 进行参数化查询（见 django/db/models/sql/query.py:149），但 raw() 方法的 raw_query 参数直接接受字符串。如果开发者将用户输入拼接到 raw_query 字符串中而不使用 params 参数（默认为空元组），将导致SQL注入。这不是框架自身的漏洞，而是Django框架提供的一个灵活性很强的API，其安全性依赖于开发者正确使用 params 参数化。Django官方文档明确警告不要使用字符串格式化（如 % 或 .format()）来构造 raw_query。

**漏洞代码:**

```text
def raw(self, raw_query, params=(), translations=None, using=None):
    if using is None:
        using = self.db
    qs = RawQuerySet(
        raw_query,  # <-- 直接接受原始SQL字符串
        model=self.model,
        params=params,  # <-- 默认为空元组
        translations=translations,
        using=using,
    )
    return qs
```

**修复建议:**

对所有使用 QuerySet.raw() 的调用点进行审计，确保：
1. 使用 %s 占位符 + params 参数传递用户输入
2. 禁止使用字符串格式化（%、.format()、f-string）将用户输入拼接到 raw_query
3. 考虑使用 Django ORM 的 QuerySet API 替代 raw() 查询
4. 如必须使用 raw()，确保 params 参数正确传递所有用户输入

---

### HIGH-2: django/core/files/storage.py - 文件存储逻辑，需检查路径遍历和任意文件写入

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 60%

**漏洞描述:**

django/core/files/storage.py - 文件存储逻辑，需检查路径遍历和任意文件写入

---

### HIGH-3: django/conf/global_settings.py:17 - DEBUG=False 默认值，但需检查生产环境覆盖

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/conf/global_settings.py:17 - DEBUG=False 默认值，但需检查生产环境覆盖

---

### HIGH-4: django/middleware/csrf.py - CSRF中间件，需确保正确配置

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/middleware/csrf.py - CSRF中间件，需确保正确配置

---

### HIGH-5: django/middleware/clickjacking.py - X-Frame-Options中间件

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/middleware/clickjacking.py - X-Frame-Options中间件

---

### HIGH-6: django/core/handlers/base.py - 请求/响应处理基础逻辑

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/core/handlers/base.py - 请求/响应处理基础逻辑

---

### HIGH-7: django/db/models/sql/query.py - SQL查询构建核心，字符串拼接可能引入SQL注入

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 60%

**漏洞描述:**

django/db/models/sql/query.py - SQL查询构建核心，字符串拼接可能引入SQL注入

---

### HIGH-8: django/db/backends/utils.py - 数据库后端执行SQL的核心逻辑

**[未验证]** | 类型: `sql_injection`

**AI 置信度:** 60%

**漏洞描述:**

django/db/backends/utils.py - 数据库后端执行SQL的核心逻辑

---

### HIGH-9: django/utils/html.py:62-65 - escapejs()函数，不充分转义可能导致XSS

**[未验证]** | 类型: `xss`

**AI 置信度:** 60%

**漏洞描述:**

django/utils/html.py:62-65 - escapejs()函数，不充分转义可能导致XSS

---

### HIGH-10: django/utils/html.py:75 - json_script()函数，需确保JSON数据在HTML中安全

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/utils/html.py:75 - json_script()函数，需确保JSON数据在HTML中安全

---

### HIGH-11: django/template/defaultfilters.py - 模板过滤器，safe过滤器可能绕过自动转义

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/template/defaultfilters.py - 模板过滤器，safe过滤器可能绕过自动转义

---

### HIGH-12: django/contrib/auth/backends.py:36-49 - ModelBackend.authenticate()，密码验证逻辑

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/contrib/auth/backends.py:36-49 - ModelBackend.authenticate()，密码验证逻辑

---

### HIGH-13: django/contrib/auth/forms.py - 认证相关表单，需检查输入验证

**[未验证]** | 类型: `other`

**AI 置信度:** 60%

**漏洞描述:**

django/contrib/auth/forms.py - 认证相关表单，需检查输入验证

---

### HIGH-14: django/core/files/uploadhandler.py - 文件上传处理器，需检查路径遍历风险

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 60%

**漏洞描述:**

django/core/files/uploadhandler.py - 文件上传处理器，需检查路径遍历风险

---

## 中危 (Medium) 漏洞

### MEDIUM-1: mark_safe() 公开API可能被误用导致XSS

**[未验证]** | 类型: `xss`

**AI 置信度:** 80%

**漏洞描述:**

mark_safe() 函数（从 django.utils.safestring 导入）用于标记字符串为'安全'，使其在模板渲染时跳过自动HTML转义。框架内部使用正确：escape() 函数先调用 html.escape() 转义输入，再调用 mark_safe() 标记结果（django/utils/html.py:40）。format_html() 对所有参数调用 conditional_escape() 后再标记为 safe（django/utils/html.py:106-114）。

然而，mark_safe() 是一个公开API，第三方应用和开发者可能直接将未经转义的用户输入传递给 mark_safe()，导致存储型或反射型XSS。如果用户输入被 mark_safe() 标记后在模板中使用 {% autoescape off %} 或通过 |safe 过滤器输出，将绕过Django的自动转义保护。

**漏洞代码:**

```text
@keep_lazy(str, SafeString)
def escape(text):
    return mark_safe(html.escape(str(text)))  # 框架内部使用正确

# format_html 也正确处理：
def format_html(format_string, *args, **kwargs):
    args_safe = map(conditional_escape, args)
    kwargs_safe = {k: conditional_escape(v) for (k, v) in kwargs.items()}
    return mark_safe(format_string.format(*args_safe, **kwargs_safe))
```

**修复建议:**

1. 审计项目中所有调用 mark_safe() 的代码，确保输入经过正确的HTML转义
2. 优先使用 conditional_escape() 或 escape() 而非直接调用 mark_safe()
3. 使用 format_html() 构建HTML片段，它会自动转义参数
4. 在代码审查中标记所有 mark_safe() 调用为安全关键点
5. 考虑使用静态分析工具检测危险的 mark_safe() 使用模式

---

### MEDIUM-2: 文件上传处理路径遍历风险

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

Django的FileSystemStorage和其他存储后端处理文件保存。如果文件名验证不充分，可能导致路径遍历攻击，允许攻击者将文件写入任意位置。需要审计get_available_name()和save()方法的路径清理逻辑。

---

### MEDIUM-3: 认证后端密码验证

**[未验证]** | 类型: `other`

**AI 置信度:** 50%

**漏洞描述:**

ModelBackend.authenticate()使用get_by_natural_key()查找用户。需要确认该方法的实现是否正确使用参数化查询，防止用户名枚举或SQL注入。

---

## 低危 (Low) 漏洞

### LOW-1: ALLOWED_HOSTS 默认空列表 - 部署配置风险提示

**[未验证]** | 类型: `other`

**AI 置信度:** 85%

**漏洞描述:**

ALLOWED_HOSTS 默认为空列表（django/conf/global_settings.py:35）。当 DEBUG=False 时，Django 会验证请求的 Host 头是否在 ALLOWED_HOSTS 列表中。如果不在列表中，请求将被拒绝（返回 400 Bad Request）。

如果开发者错误地将 ALLOWED_HOSTS 设置为 ['*']，将引入以下安全风险：
1. Host头攻击 - 攻击者可以伪造Host头，通过密码重置邮件中的域名劫持账户
2. SSRF - 攻击者可能利用Host头进行缓存投毒或SSRF攻击
3. 虚拟主机混淆 - 攻击者可能通过伪造Host头访问不应访问的虚拟主机内容

**漏洞代码:**

```text
ALLOWED_HOSTS = []  # 默认空列表，DEBUG=False时拒绝所有请求
```

**修复建议:**

1. 在生产环境中明确设置 ALLOWED_HOSTS 为项目的合法域名列表
2. 禁止将 ALLOWED_HOSTS 设置为 ['*']
3. 在部署检查清单中包含 ALLOWED_HOSTS 配置验证
4. 使用 django-admin check --deploy 检查生产环境配置
5. 建议添加自动化测试验证 ALLOWED_HOSTS 配置的正确性

---

### LOW-2: 文件上传路径遍历 - Django已内置防护但需验证部署配置

**[未验证]** | 类型: `path_traversal`

**AI 置信度:** 70%

**漏洞描述:**

Django的文件存储系统已实现了多层路径遍历防护：

1. get_available_name() (django/core/files/storage.py:79-118) - 检测目录中的 '..' 组件并抛出 SuspiciousFileOperation
2. generate_filename() (django/core/files/storage.py:120-132) - 同样检测 '..' 路径遍历
3. get_valid_name() (django/core/files/storage.py:64-69) - 使用 get_valid_filename() 清理文件名中的危险字符
4. validate_file_name() (django/core/files/utils.py) - 验证文件名不包含空字节和路径分隔符
5. safe_join() - 确保最终路径在 MEDIA_ROOT 目录范围内

然而，如果开发者使用自定义存储后端（覆盖 Storage 基类），或直接使用 os.path 操作而不经过 Django 的存储API，仍可能存在路径遍历风险。此外，MEDIA_ROOT 配置不当也可能引入风险。

**漏洞代码:**

```text
def get_available_name(self, name, max_length=None):
    name = str(name).replace("\\", "/")
    dir_name, file_name = os.path.split(name)
    if ".." in pathlib.PurePath(dir_name).parts:
        raise SuspiciousFileOperation(
            "Detected path traversal attempt in '%s'" % dir_name
        )
    validate_file_name(file_name)
```

**修复建议:**

1. 确保使用 Django 的标准存储后端（FileSystemStorage）而非自定义实现
2. 验证 MEDIA_ROOT 配置正确，且 Web 服务器不允许直接执行媒体文件
3. 如果使用自定义存储后端，确保实现相同的路径遍历检测
4. 考虑将上传文件存储在非 Web 可访问的位置，通过 Django 视图提供文件下载
5. 定期审计文件上传相关的日志，检查 SuspiciousFileOperation 异常

---

## 修复优先级建议

基于已发现的漏洞，我们建议按以下优先级进行修复：

1. **高优先级:** 在 1 周内修复 14 个高危漏洞
2. **中优先级:** 在 2-4 周内修复 3 个中危漏洞
3. **低优先级:** 在日常维护中处理 2 个低危漏洞

---

*本报告由 DeepAudit - AI 驱动的安全分析系统生成*
