# Manual Validation Template

Finding: `ee20a9422f6a`
Location: `src/openvpn/push_util.c:86`
Category: `Buffer Overflow`

Code context:

```text
83: {
84:     char *ret = gc_malloc((strlen(src) + 1) * sizeof(char), true, gc);
85: 
86:     strcpy(ret, src);
87:     return ret;
88: }
89: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.