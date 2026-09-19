# Manual Validation Template

Finding: `76e5a0b30132`
Location: `thinkphp/library/think/console/output/Ask.php:212`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
209: 
210:             shell_exec('stty -echo');
211:             $value = fgets($inputStream, 4096);
212:             shell_exec(sprintf('stty %s', $sttyMode));
213: 
214:             if (false === $value) {
215:                 throw new \RuntimeException('Aborted');
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.