# Manual Validation Template

Finding: `d0b1c4ae1e2e`
Location: `src/openvpn/env_set.c:310`
Category: `Buffer Overflow`

Code context:

```text
307:     unsigned int counter = 1;
308:     const size_t tmpname_len = strlen(name) + 5; /* 3 digits counter max */
309:     char *tmpname = gc_malloc(tmpname_len, true, NULL);
310:     strcpy(tmpname, name);
311:     while (NULL != env_set_get(es, tmpname) && counter < 1000)
312:     {
313:         ASSERT(openvpn_snprintf(tmpname, tmpname_len, "%s_%u", name, counter));
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.