# Manual Validation Template

Finding: `e86a582303a4`
Location: `thinkphp/library/think/console/output/Ask.php:197`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
194:         if ('\\' === DIRECTORY_SEPARATOR) {
195:             $exe = __DIR__ . '/../bin/hiddeninput.exe';
196: 
197:             $value = rtrim(shell_exec($exe));
198:             $this->output->writeln('');
199: 
200:             if (isset($tmpExe)) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.