# Manual Validation Template

Finding: `9c3f34d0a586`
Location: `src/openvpn/buffer.h:1152`
Category: `Integer Overflow`

Code context:

```text
1149: {
1150:     struct buffer_entry *head; /* next item to pop/peek */
1151:     struct buffer_entry *tail; /* last item pushed */
1152:     size_t size;               /* current number of entries */
1153:     size_t max_size;           /* maximum size list should grow to */
1154: };
1155: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.