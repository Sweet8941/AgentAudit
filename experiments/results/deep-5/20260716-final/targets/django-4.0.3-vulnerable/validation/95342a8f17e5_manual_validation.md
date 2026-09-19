# Manual Validation Template

Finding: `95342a8f17e5`
Location: `django/contrib/admin/static/admin/js/admin/DateTimeShortcuts.js:393`
Category: `correctness`

Code context:

```text
390:         handleCalendarCallback: function(num) {
391:             let format = get_format('DATE_INPUT_FORMATS')[0];
392:             // the format needs to be escaped a little
393:             format = format.replace('\\', '\\\\')
394:                 .replace('\r', '\\r')
395:                 .replace('\n', '\\n')
396:                 .replace('\t', '\\t')
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.