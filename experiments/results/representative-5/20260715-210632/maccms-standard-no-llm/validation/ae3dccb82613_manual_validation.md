# Manual Validation Template

Finding: `ae3dccb82613`
Location: `application/common/extend/pay/Codepay.php:77`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
74: 
75:         $GLOBALS['config']['pay'] = config('maccms.pay');
76: 
77:         if (!$param['pay_no'] || md5(substr($sign,0,-1).trim( $GLOBALS['config']['pay']['codepay']['appkey'])) != $param['sign']) {
78:             echo 'fail';
79:         }
80:         else{
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.