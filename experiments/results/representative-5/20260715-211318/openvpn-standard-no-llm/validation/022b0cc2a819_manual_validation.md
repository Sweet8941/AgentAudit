# Manual Validation Template

Finding: `022b0cc2a819`
Location: `src/openvpn/auth_token.c:355`
Category: `Buffer Overflow`

Code context:

```text
352:         ret |= AUTH_TOKEN_HMAC_OK;
353:         ret |= AUTH_TOKEN_VALID_EMPTYUSER;
354:         /* overwrite the username of the client with the empty one */
355:         strcpy(up->username, "");
356:     }
357:     else
358:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.