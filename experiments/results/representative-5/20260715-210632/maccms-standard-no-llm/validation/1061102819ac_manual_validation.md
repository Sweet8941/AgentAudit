# Manual Validation Template

Finding: `1061102819ac`
Location: `thinkphp/library/think/Process.php:231`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
228:             }
229:         }
230: 
231:         $this->process = proc_open($commandline, $descriptors, $this->processPipes->pipes, $this->cwd, $this->env, $this->options);
232: 
233:         if (!is_resource($this->process)) {
234:             throw new \RuntimeException('Unable to launch a new process.');
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.