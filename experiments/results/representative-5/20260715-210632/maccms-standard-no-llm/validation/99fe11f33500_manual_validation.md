# Manual Validation Template

Finding: `99fe11f33500`
Location: `thinkphp/library/think/console/output/Ask.php:227`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
224:         if (false !== $shell = $this->getShell()) {
225:             $readCmd = $shell === 'csh' ? 'set mypassword = $<' : 'read -r mypassword';
226:             $command = sprintf("/usr/bin/env %s -c 'stty -echo; %s; stty echo; echo \$mypassword'", $shell, $readCmd);
227:             $value   = rtrim(shell_exec($command));
228:             $this->output->writeln('');
229: 
230:             return $value;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.