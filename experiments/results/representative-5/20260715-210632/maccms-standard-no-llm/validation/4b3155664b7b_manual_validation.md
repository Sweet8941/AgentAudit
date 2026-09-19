# Manual Validation Template

Finding: `4b3155664b7b`
Location: `application/common.php:1033`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
1030:             }else if (substr($a, 0, 3) == 110) {
1031:                 $r[] = substr($str, $i, 2);
1032:                 $i += 1;
1033:             }else if (substr($a, 0, 4) == 1110) {
1034:                 $r[] = substr($str, $i, 3);
1035:                 $i += 2;
1036:             }else{
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.