# Manual Validation Template

Finding: `caa1a9662996`
Location: `application/common/model/Collect.php:108`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
105: 
106:     public function check_flag($param)
107:     {
108:         if($param['cjflag'] != md5($param['cjurl'])){
109:             return ['code'=>9001, 'msg'=>lang('model/collect/flag_err')];
110:         }
111:         return ['code'=>1,'msg'=>'ok'];
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.