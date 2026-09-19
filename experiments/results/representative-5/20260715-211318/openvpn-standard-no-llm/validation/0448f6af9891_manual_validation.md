# Manual Validation Template

Finding: `0448f6af9891`
Location: `src/openvpn/cryptoapi.c:365`
Category: `Integer Overflow`

Code context:

```text
362:     }
363: 
364:     /* NCryptSignHash returns r|s -- convert to DER encoded buffer expected by OpenSSL */
365:     int derlen = ecdsa_bin2der(sig, (int)len, *siglen);
366:     if (derlen <= 0)
367:     {
368:         return 0;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.