# Manual Validation Template

Finding: `a4c6ea2951c2`
Location: `modules/aaa/mod_authnz_ldap.c:320`
Category: `Buffer Overflow`

Code context:

```text
317: 
318:     if (nofilter) { 
319:         if (q + 1 <= filtbuf_end)
320:             strcat(filtbuf, ")");
321:     } 
322:     else { 
323:         if (q + 2 <= filtbuf_end)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.