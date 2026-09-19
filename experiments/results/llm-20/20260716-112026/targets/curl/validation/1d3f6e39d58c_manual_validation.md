# Manual Validation Template

Finding: `1d3f6e39d58c`
Location: `lib/asyn-ares.c:760`
Category: `Buffer Overflow`

Code context:

```text
757: 
758:   res = calloc(sizeof(struct thread_data) + namelen, 1);
759:   if(res) {
760:     strcpy(res->hostname, hostname);
761:     data->state.async.hostname = res->hostname;
762:     data->state.async.port = port;
763:     data->state.async.done = FALSE;   /* not done */
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.