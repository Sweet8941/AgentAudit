# Manual Validation Template

Finding: `3eabf283fa35`
Location: `django/contrib/admin/helpers.py:193`
Category: `Bandit B308`

Code context:

```text
190:         # checkboxes should not have a label suffix as the checkbox appears
191:         # to the left of the label.
192:         return self.field.label_tag(
193:             contents=mark_safe(contents),
194:             attrs=attrs,
195:             label_suffix="" if self.is_checkbox else None,
196:             tag=tag,
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.