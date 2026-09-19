# Manual Validation Template

Finding: `65f0fbdd140c`
Location: `src/openvpn/socket.c:423`
Category: `Buffer Overflow`

Code context:

```text
420:     int val;
421:     socklen_t len = sizeof(val);
422: 
423:     if (getsockopt(sd, SOL_SOCKET, SO_SNDBUF, (void *)&val, &len) == 0 && len == sizeof(val))
424:     {
425:         return val;
426:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.