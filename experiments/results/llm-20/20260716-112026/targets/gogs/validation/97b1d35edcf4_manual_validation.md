# Manual Validation Template

Finding: `97b1d35edcf4`
Location: `internal/cmd/hook.go:146`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
143: 	if conf.IsWindowsRuntime() {
144: 		hookCmd = exec.Command("bash.exe", "custom_hooks/pre-receive")
145: 	} else {
146: 		hookCmd = exec.Command(customHooksPath)
147: 	}
148: 	hookCmd.Dir = db.RepoPath(os.Getenv(db.ENV_REPO_OWNER_NAME), os.Getenv(db.ENV_REPO_NAME))
149: 	hookCmd.Stdout = os.Stdout
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.