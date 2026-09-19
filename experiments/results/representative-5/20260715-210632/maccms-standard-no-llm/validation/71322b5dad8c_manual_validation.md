# Manual Validation Template

Finding: `71322b5dad8c`
Location: `application/common/util/OpenccConverter.php:52`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
49:             1 => ['pipe', 'w'],
50:             2 => ['pipe', 'w'],
51:         ];
52:         $proc = @proc_open($cmd, $descriptors, $pipes, null, null, ['bypass_shell' => false]);
53:         if (!is_resource($proc)) {
54:             return null;
55:         }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.