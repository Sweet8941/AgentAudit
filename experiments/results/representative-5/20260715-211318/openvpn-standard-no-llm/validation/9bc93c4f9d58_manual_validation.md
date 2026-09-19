# Manual Validation Template

Finding: `9bc93c4f9d58`
Location: `src/openvpn/crypto_mbedtls_legacy.c:713`
Category: `Integer Overflow`

Code context:

```text
710: int
711: cipher_ctx_final(mbedtls_cipher_context_t *ctx, uint8_t *dst, int *dst_len)
712: {
713:     size_t s_dst_len = *dst_len;
714: 
715:     if (!mbed_ok(mbedtls_cipher_finish(ctx, dst, &s_dst_len)))
716:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.