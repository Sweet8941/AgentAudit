# Manual Validation Template

Finding: `85c63ea5395e`
Location: `src/openvpn/env_set.c:334`
Category: `Buffer Overflow`

Code context:

```text
331:     unsigned int counter = 1;
332:     const size_t tmpname_len = strlen(name) + 5; /* 3 digits counter max */
333:     char *tmpname = gc_malloc(tmpname_len, true, NULL);
334:     strcpy(tmpname, name);
335:     while (NULL != env_set_get(es, tmpname) && counter < 1000)
336:     {
337:         ASSERT(checked_snprintf(tmpname, tmpname_len, "%s_%u", name, counter));
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.