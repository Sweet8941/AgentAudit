# Manual Validation Template

Finding: `695bb81826df`
Location: `application/common/extend/sms/Qcloud.php:158`
Category: `CWE-319: Cleartext Transmission of Sensitive Information`

Code context:

```text
155:         curl_setopt($curl, CURLOPT_CONNECTTIMEOUT, 60);
156:         curl_setopt($curl, CURLOPT_POSTFIELDS, json_encode($dataObj));
157:         curl_setopt($curl, CURLOPT_SSL_VERIFYHOST, 0);
158:         curl_setopt($curl, CURLOPT_SSL_VERIFYPEER, 0);
159: 
160:         $ret = curl_exec($curl);
161:         if (false == $ret) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.