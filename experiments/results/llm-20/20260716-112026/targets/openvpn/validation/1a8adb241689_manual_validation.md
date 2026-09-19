# Manual Validation Template

Finding: `1a8adb241689`
Location: `src/openvpn/auth_token.c:344`
Category: `Buffer Overflow`

Code context:

```text
341:         ret |= AUTH_TOKEN_HMAC_OK;
342:         ret |= AUTH_TOKEN_VALID_EMPTYUSER;
343:         /* overwrite the username of the client with the empty one */
344:         strcpy(up->username, "");
345:     }
346:     else
347:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.