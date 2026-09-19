# Manual Validation Template

Finding: `244e8ab867be`
Location: `lib/cf-socket.c:386`
Category: `Buffer Overflow`

Code context:

```text
383:   if(detectOsState == DETECT_OS_VISTA_OR_LATER)
384:     return;
385: 
386:   if(getsockopt(sockfd, SOL_SOCKET, SO_SNDBUF, (char *)&curval, &curlen) == 0)
387:     if(curval > val)
388:       return;
389: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.