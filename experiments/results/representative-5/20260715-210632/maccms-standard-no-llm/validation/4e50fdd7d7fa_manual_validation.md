# Manual Validation Template

Finding: `4e50fdd7d7fa`
Location: `application/common.php:1019`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
1016:         if ($n < $start){
1017:             if (substr($a, 0, 1) == 0) {
1018:             }
1019:             else if (substr($a, 0, 3) == 110) {
1020:                 $i += 1;
1021:             }
1022:             else if (substr($a, 0, 4) == 1110) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.