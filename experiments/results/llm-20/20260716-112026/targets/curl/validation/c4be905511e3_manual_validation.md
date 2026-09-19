# Manual Validation Template

Finding: `c4be905511e3`
Location: `lib/cf-socket.c:619`
Category: `Buffer Overflow`

Code context:

```text
616:       if(getsockname(sockfd, (struct sockaddr *) &add, &size) < 0) {
617:         char buffer[STRERROR_LEN];
618:         data->state.os_errno = error = SOCKERRNO;
619:         failf(data, "getsockname() failed with errno %d: %s",
620:               error, Curl_strerror(error, buffer, sizeof(buffer)));
621:         return CURLE_INTERFACE_FAILED;
622:       }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.