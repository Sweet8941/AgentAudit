# Manual Validation Template

Finding: `2a979394b2ae`
Location: `src/openvpn/socket.c:3101`
Category: `Buffer Overflow`

Code context:

```text
3098: #elif defined(SO_PEERCRED)
3099:     struct ucred peercred;
3100:     socklen_t so_len = sizeof(peercred);
3101:     if (getsockopt(sd, SOL_SOCKET, SO_PEERCRED, &peercred, &so_len) == -1)
3102:     {
3103:         return false;
3104:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.