# Manual Validation Template

Finding: `2a7ecd9f4325`
Location: `application/common.php:1030`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
1027:         else{
1028:             if (substr($a, 0, 1) == 0) {
1029:                 $r[] = substr($str, $i, 1);
1030:             }else if (substr($a, 0, 3) == 110) {
1031:                 $r[] = substr($str, $i, 2);
1032:                 $i += 1;
1033:             }else if (substr($a, 0, 4) == 1110) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.