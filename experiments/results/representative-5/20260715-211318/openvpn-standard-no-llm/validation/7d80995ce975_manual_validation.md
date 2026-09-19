# Manual Validation Template

Finding: `7d80995ce975`
Location: `src/openvpn/cryptoapi.c:408`
Category: `Integer Overflow`

Code context:

```text
405:     }
406:     else if (!strcmp(sigalg.padmode, "pss"))
407:     {
408:         int saltlen = (int)tbslen; /* digest size by default */
409:         if (!strcmp(sigalg.saltlen, "max"))
410:         {
411:             saltlen = xkey_max_saltlen(EVP_PKEY_bits(cd->pubkey), saltlen);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.