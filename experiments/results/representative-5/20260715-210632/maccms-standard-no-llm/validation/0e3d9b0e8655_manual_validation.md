# Manual Validation Template

Finding: `0e3d9b0e8655`
Location: `application/common.php:1022`
Category: `CWE-697: Incorrect Comparison`

Code context:

```text
1019:             else if (substr($a, 0, 3) == 110) {
1020:                 $i += 1;
1021:             }
1022:             else if (substr($a, 0, 4) == 1110) {
1023:                 $i += 2;
1024:             }
1025:             $n++;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.