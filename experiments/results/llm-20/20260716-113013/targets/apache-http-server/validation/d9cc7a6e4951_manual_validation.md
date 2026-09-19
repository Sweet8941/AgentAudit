# Manual Validation Template

Finding: `d9cc7a6e4951`
Location: `modules/mappers/mod_rewrite.c:611`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
608: 
609:     case 'w':
610:     case 'W':
611:         if (!ap_cstr_casecmpn(uri, "s://", 4)) {        /* ws://     */
612:             *sqs = 1;
613:             return 5;
614:         }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.