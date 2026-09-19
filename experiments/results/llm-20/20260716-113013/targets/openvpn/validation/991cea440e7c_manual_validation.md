# Manual Validation Template

Finding: `991cea440e7c`
Location: `src/openvpn/mudp.c:349`
Category: `Buffer Overflow`

Code context:

```text
346:     }
347:     else if (status & TUN_READ)
348:     {
349:         strcat(buf, "TR/");
350:     }
351:     else if (status & TUN_WRITE)
352:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.