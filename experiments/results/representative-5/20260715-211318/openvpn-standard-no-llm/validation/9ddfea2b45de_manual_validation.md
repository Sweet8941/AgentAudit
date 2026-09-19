# Manual Validation Template

Finding: `9ddfea2b45de`
Location: `src/openvpn/crypto_openssl.c:726`
Category: `Buffer Overflow`

Code context:

```text
723:         goto cleanup;
724:     }
725: 
726:     strcpy(mode_str, "-CBC");
727: 
728:     cbc_cipher = EVP_CIPHER_fetch(NULL, translate_cipher_name_from_openvpn(name), NULL);
729:     if (cbc_cipher)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.