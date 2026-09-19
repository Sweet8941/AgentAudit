# Manual Validation Template

Finding: `ca61ecc63cb2`
Location: `lib/cf-socket.c:937`
Category: `Buffer Overflow`

Code context:

```text
934:     memset(&ssloc, 0, sizeof(ssloc));
935:     if(getsockname(ctx->sock, (struct sockaddr*) &ssloc, &slen)) {
936:       int error = SOCKERRNO;
937:       failf(data, "getsockname() failed with errno %d: %s",
938:             error, Curl_strerror(error, buffer, sizeof(buffer)));
939:       return CURLE_FAILED_INIT;
940:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.