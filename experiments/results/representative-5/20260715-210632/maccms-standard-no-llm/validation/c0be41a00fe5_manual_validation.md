# Manual Validation Template

Finding: `c0be41a00fe5`
Location: `application/common.php:939`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
936:         curl_setopt($ch, CURLOPT_FOLLOWLOCATION, 0);
937:     }
938:     else{
939:         curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, 0);
940:         curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 2);
941:     }
942: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.