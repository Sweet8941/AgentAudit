# Manual Validation Template

Finding: `1351ab0416e2`
Location: `src/openvpn/ps.c:342`
Category: `Buffer Overflow`

Code context:

```text
339:     socklen_t slen = sizeof(from.addr);
340:     socklen_t dlen = sizeof(to.addr);
341:     if (!getpeername(pc->sd, (struct sockaddr *)&from.addr.sa, &slen)
342:         && !getsockname(cp->sd, (struct sockaddr *)&to.addr.sa, &dlen))
343:     {
344:         struct gc_arena gc = gc_new();
345:         const char *f = print_openvpn_sockaddr(&from, &gc);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.