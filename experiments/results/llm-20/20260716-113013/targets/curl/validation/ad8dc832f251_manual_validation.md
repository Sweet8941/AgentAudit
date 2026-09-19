# Manual Validation Template

Finding: `ad8dc832f251`
Location: `lib/connect.c:463`
Category: `Buffer Overflow`

Code context:

```text
460: 
461: 
462:   /* Don't close a previous cfilter yet to ensure that the next IP's
463:      socket gets a different file descriptor, which can prevent bugs when
464:      the curl_multi_socket_action interface is used with certain select()
465:      replacements such as kqueue. */
466:   result = baller->cf_create(&baller->cf, data, cf->conn, baller->addr,
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.