# Manual Validation Template

Finding: `2c50c2dbc321`
Location: `application/common/extend/sms/Aliyun.php:79`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
76:         ));
77: 
78:         if(substr($url, 0,5) == 'https') {
79:             curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, false);
80:             curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, false);
81:         }
82: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.