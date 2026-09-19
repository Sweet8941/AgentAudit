# Manual Validation Template

Finding: `07295a48ba75`
Location: `src/openvpn/base64.c:57`
Category: `Integer Overflow`

Code context:

```text
54:     {
55:         return -1;
56:     }
57:     size_t out_size = (size_t)size * 4 / 3 + 4;
58:     if (out_size > INT_MAX)
59:     {
60:         return -1;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.