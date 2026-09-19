# Manual Validation Template

Finding: `c8328bde3f21`
Location: `lib/cf-socket.c:935`
Category: `Buffer Overflow`

Code context:

```text
932:     curl_socklen_t slen = sizeof(struct Curl_sockaddr_storage);
933: 
934:     memset(&ssloc, 0, sizeof(ssloc));
935:     if(getsockname(ctx->sock, (struct sockaddr*) &ssloc, &slen)) {
936:       int error = SOCKERRNO;
937:       failf(data, "getsockname() failed with errno %d: %s",
938:             error, Curl_strerror(error, buffer, sizeof(buffer)));
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.