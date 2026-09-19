# Manual Validation Template

Finding: `300ec5d1e609`
Location: `application/common/util/VodAiCover.php:504`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
501:         curl_setopt($ch, CURLOPT_RETURNTRANSFER, 1);
502:         curl_setopt($ch, CURLOPT_CONNECTTIMEOUT, min(30, $timeout));
503:         curl_setopt($ch, CURLOPT_TIMEOUT, $timeout);
504:         curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, 0);
505:         curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 0);
506:         curl_setopt($ch, CURLOPT_HTTPHEADER, $headers);
507:         $out = curl_exec($ch);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.