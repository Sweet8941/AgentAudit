# Manual Validation Template

Finding: `34222124a4e6`
Location: `src/openvpn/manage.c:2080`
Category: `Buffer Overflow`

Code context:

```text
2077:             const struct sockaddr *man_addr = man->settings.local->ai_addr;
2078:             struct sockaddr_storage addr;
2079:             socklen_t addrlen = sizeof(addr);
2080:             if (!getsockname(man->connection.sd_top, (struct sockaddr *)&addr, &addrlen))
2081:             {
2082:                 man_addr = (struct sockaddr *)&addr;
2083:             }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.