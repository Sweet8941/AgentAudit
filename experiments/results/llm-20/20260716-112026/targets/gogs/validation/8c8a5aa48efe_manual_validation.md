# Manual Validation Template

Finding: `8c8a5aa48efe`
Location: `internal/cmd/hook.go:180`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
177: 	if conf.IsWindowsRuntime() {
178: 		hookCmd = exec.Command("bash.exe", append([]string{"custom_hooks/update"}, args...)...)
179: 	} else {
180: 		hookCmd = exec.Command(customHooksPath, args...)
181: 	}
182: 	hookCmd.Dir = db.RepoPath(os.Getenv(db.ENV_REPO_OWNER_NAME), os.Getenv(db.ENV_REPO_NAME))
183: 	hookCmd.Stdout = os.Stdout
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.