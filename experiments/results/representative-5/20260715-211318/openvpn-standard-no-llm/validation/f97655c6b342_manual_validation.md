# Manual Validation Template

Finding: `f97655c6b342`
Location: `src/openvpn/crypto_epoch.c:67`
Category: `Integer Overflow`

Code context:

```text
64:         t_prev_len = digest_size;
65: 
66:         /* Copy a full hmac output or remaining bytes */
67:         size_t out_offset = (block - 1) * digest_size;
68:         size_t copylen = min_size(digest_size, out_len - out_offset);
69: 
70:         memcpy(out + out_offset, t_prev, copylen);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.