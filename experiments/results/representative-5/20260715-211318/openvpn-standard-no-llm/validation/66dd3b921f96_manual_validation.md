# Manual Validation Template

Finding: `66dd3b921f96`
Location: `src/openvpn/ssl_verify.c:871`
Category: `CWE-676: Use of Potentially Dangerous Function`

Code context:

```text
868:         return false;
869:     }
870: 
871:     const char *client_method = strtok(iv_sso, ",");
872:     bool supported = false;
873: 
874:     while (client_method)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.