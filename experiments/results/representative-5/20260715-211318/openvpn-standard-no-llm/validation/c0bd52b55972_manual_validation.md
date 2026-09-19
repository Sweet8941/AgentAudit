# Manual Validation Template

Finding: `c0bd52b55972`
Location: `src/plugins/auth-pam/auth-pam.c:347`
Category: `Buffer Overflow`

Code context:

```text
344:     /* decode error: reinstate original value of up->password and return */
345:     plugin_secure_memzero(up->password, sizeof(up->password));
346:     plugin_secure_memzero(up->response, sizeof(up->response));
347:     strcpy(up->password, tmp); /* tmp is guaranteed to fit in up->password */
348: 
349:     plugin_log(PLOG_ERR, MODULE, "base64 decode error while parsing static challenge password");
350: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.