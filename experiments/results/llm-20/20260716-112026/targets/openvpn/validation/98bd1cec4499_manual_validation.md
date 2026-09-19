# Manual Validation Template

Finding: `98bd1cec4499`
Location: `src/openvpn/crypto_openssl.c:709`
Category: `Buffer Overflow`

Code context:

```text
706:         goto cleanup;
707:     }
708: 
709:     strcpy(mode_str, "-CBC");
710: 
711:     cbc_cipher = EVP_CIPHER_fetch(NULL, translate_cipher_name_from_openvpn(name), NULL);
712:     if (cbc_cipher)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.