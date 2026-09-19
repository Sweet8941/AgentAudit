# Manual Validation Template

Finding: `a23c7bdc22d2`
Location: `contrib/pr/checkout.go:258`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
255: 
256: func runCmd(cmd ...string) {
257: 	log.Printf("Executing : %s ...\n", cmd)
258: 	c := exec.Command(cmd[0], cmd[1:]...)
259: 	c.Stdout = os.Stdout
260: 	c.Stderr = os.Stderr
261: 	if err := c.Start(); err != nil {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.