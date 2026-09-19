# Manual Validation Template

Finding: `599d548bbf06`
Location: `src/openvpn/mstats.c:102`
Category: `Buffer Overflow`

Code context:

```text
99:     }
100: 
101:     /* save filename so we can delete it later */
102:     strcpy(mmap_fn, fn);
103: 
104:     /* save a global pointer to memory-mapped region */
105:     mmap_stats = (struct mmap_stats *)data;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.