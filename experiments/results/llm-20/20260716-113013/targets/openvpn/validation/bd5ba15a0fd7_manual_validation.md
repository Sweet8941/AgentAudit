# Manual Validation Template

Finding: `bd5ba15a0fd7`
Location: `src/openvpn/mudp.c:345`
Category: `Buffer Overflow`

Code context:

```text
342:     }
343:     else if (status & SOCKET_WRITE)
344:     {
345:         strcat(buf, "SW/");
346:     }
347:     else if (status & TUN_READ)
348:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.