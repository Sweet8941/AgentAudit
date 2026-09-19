# Manual Validation Template

Finding: `3216439ffaac`
Location: `src/openvpn/crypto_mbedtls_legacy.c:698`
Category: `Integer Overflow`

Code context:

```text
695: cipher_ctx_update(mbedtls_cipher_context_t *ctx, uint8_t *dst, int *dst_len, uint8_t *src,
696:                   int src_len)
697: {
698:     size_t s_dst_len = *dst_len;
699: 
700:     if (!mbed_ok(mbedtls_cipher_update(ctx, src, (size_t)src_len, dst, &s_dst_len)))
701:     {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.