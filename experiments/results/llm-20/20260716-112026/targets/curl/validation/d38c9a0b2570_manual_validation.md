# Manual Validation Template

Finding: `d38c9a0b2570`
Location: `lib/cf-socket.c:616`
Category: `Buffer Overflow`

Code context:

```text
613:       struct Curl_sockaddr_storage add;
614:       curl_socklen_t size = sizeof(add);
615:       memset(&add, 0, sizeof(struct Curl_sockaddr_storage));
616:       if(getsockname(sockfd, (struct sockaddr *) &add, &size) < 0) {
617:         char buffer[STRERROR_LEN];
618:         data->state.os_errno = error = SOCKERRNO;
619:         failf(data, "getsockname() failed with errno %d: %s",
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.