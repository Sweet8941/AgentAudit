# Manual Validation Template

Finding: `d29f7964e7ad`
Location: `application/common.php:983`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
980:     }
981:     else{
982:         // 默认分支保持原行为，兼容采集/插件商店等第三方源（证书可能自签/过期/域名不匹配）。
983:         curl_setopt($ch, CURLOPT_SSL_VERIFYPEER, 0);
984:         curl_setopt($ch, CURLOPT_SSL_VERIFYHOST, 1);
985:     }
986:     if(!empty($cookie)){
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.