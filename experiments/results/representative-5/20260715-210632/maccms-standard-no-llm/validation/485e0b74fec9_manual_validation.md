# Manual Validation Template

Finding: `485e0b74fec9`
Location: `application/common/extend/pay/Zhapay.php:78`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
75: 
76:         $GLOBALS['config']['pay'] = config('maccms.pay');
77: 
78:         if (!$param['transaction_id'] || md5($sign. $GLOBALS['config']['pay']['zhapay']['appkey']) != $param['sign']) {
79:             echo 'fail';
80:         }
81:         else{
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.