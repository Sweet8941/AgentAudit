# Manual Validation Template

Finding: `479b637059d2`
Location: `src/openvpn/crypto.c:1560`
Category: `Integer Overflow`

Code context:

```text
1557: {
1558:     struct gc_arena gc = gc_new();
1559: 
1560:     int nbits = nkeys * sizeof(struct key) * 8;
1561: 
1562:     /* must be large enough to hold full key file */
1563:     struct buffer out = alloc_buf_gc(2048, &gc);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.