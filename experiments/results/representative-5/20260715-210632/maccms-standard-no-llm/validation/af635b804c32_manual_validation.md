# Manual Validation Template

Finding: `af635b804c32`
Location: `application/common/util/VodAiCover.php:524`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
521:         curl_setopt($ch, CURLOPT_FOLLOWLOCATION, 0);
522:         curl_setopt($ch, CURLOPT_CONNECTTIMEOUT, min(30, $timeout));
523:         curl_setopt($ch, CURLOPT_TIMEOUT, $timeout);
524:         curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, 0);
525:         curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 0);
526:         $out = curl_exec($ch);
527:         curl_close($ch);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.