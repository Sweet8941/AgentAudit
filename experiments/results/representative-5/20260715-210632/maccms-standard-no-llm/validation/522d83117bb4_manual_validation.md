# Manual Validation Template

Finding: `522d83117bb4`
Location: `application/common.php:1017`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
1014:         $a = substr( '00000000 '.$a, -8);
1015: 
1016:         if ($n < $start){
1017:             if (substr($a, 0, 1) == 0) {
1018:             }
1019:             else if (substr($a, 0, 3) == 110) {
1020:                 $i += 1;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.