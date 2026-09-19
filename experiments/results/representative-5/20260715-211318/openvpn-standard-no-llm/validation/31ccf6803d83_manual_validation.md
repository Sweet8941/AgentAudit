# Manual Validation Template

Finding: `31ccf6803d83`
Location: `src/openvpn/socks.c:327`
Category: `Buffer Overflow`

Code context:

```text
324:     }
325: 
326:     struct servent *service;
327:     service = getservbyname(servname, NULL);
328:     if (service)
329:     {
330:         return service->s_port;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.