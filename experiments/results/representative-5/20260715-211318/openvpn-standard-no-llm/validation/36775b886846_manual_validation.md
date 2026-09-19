# Manual Validation Template

Finding: `36775b886846`
Location: `src/openvpn/ssl_verify.c:881`
Category: `CWE-676: Use of Potentially Dangerous Function`

Code context:

```text
878:             supported = true;
879:             break;
880:         }
881:         client_method = strtok(NULL, ",");
882:     }
883: 
884:     gc_free(&gc);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.