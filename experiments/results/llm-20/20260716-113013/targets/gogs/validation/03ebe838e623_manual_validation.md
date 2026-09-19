# Manual Validation Template

Finding: `03ebe838e623`
Location: `internal/ssh/ssh.go:81`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
78: 
79: 					args := []string{"serv", "key-" + keyID, "--config=" + conf.CustomConf}
80: 					log.Trace("SSH: Arguments: %v", args)
81: 					cmd := exec.Command(conf.AppPath(), args...)
82: 					cmd.Env = append(os.Environ(), "SSH_ORIGINAL_COMMAND="+cmdName)
83: 
84: 					stdout, err := cmd.StdoutPipe()
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.