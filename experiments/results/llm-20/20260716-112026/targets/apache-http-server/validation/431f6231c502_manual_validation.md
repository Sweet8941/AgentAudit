# Manual Validation Template

Finding: `431f6231c502`
Location: `modules/arch/netware/mod_nw_ssl.c:555`
Category: `Buffer Overflow`

Code context:

```text
552:     new->fd = -1;
553:     new->used = 0;
554:     new->next = ap_seclisteners;
555:     strcpy(new->key, key);
556:     new->mutual = (mutual) ? 1 : 0;
557:     new->addr = addr;
558:     new->port = port;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.