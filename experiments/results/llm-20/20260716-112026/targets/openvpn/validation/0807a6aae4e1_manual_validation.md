# Manual Validation Template

Finding: `0807a6aae4e1`
Location: `src/openvpn/mudp.c:341`
Category: `Buffer Overflow`

Code context:

```text
338:     buf[0] = 0;
339:     if (status & SOCKET_READ)
340:     {
341:         strcat(buf, "SR/");
342:     }
343:     else if (status & SOCKET_WRITE)
344:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.