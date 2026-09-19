# Manual Validation Template

Finding: `9ab2d92cc060`
Location: `lib/curl_ntlm_core.c:48`
Category: `Buffer Overflow`

Code context:

```text
45:    8. USE_WIN32_CRYPTO
46: 
47:    This ensures that:
48:    - the same SSL branch gets activated throughout this source
49:      file even if multiple backends are enabled at the same time.
50:    - OpenSSL has higher priority than Windows Crypt, due
51:      to issues with the latter supporting NTLM2Session responses
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.