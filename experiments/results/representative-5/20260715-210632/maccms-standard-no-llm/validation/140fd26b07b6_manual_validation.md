# Manual Validation Template

Finding: `140fd26b07b6`
Location: `application/common/extend/pay/Epay.php:77`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
74:         }
75: 
76:         $epay_config = $GLOBALS['config']['pay']['epay'];
77:         if (!$param['out_trade_no'] || md5(substr($sign, 0, -1) . trim($epay_config['appkey'])) != $param['sign']) {
78:             echo 'fail';
79:         }
80:         else{
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.