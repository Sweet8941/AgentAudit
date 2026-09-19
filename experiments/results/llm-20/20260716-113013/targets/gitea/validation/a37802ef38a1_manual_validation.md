# Manual Validation Template

Finding: `a37802ef38a1`
Location: `modules/process/manager.go:164`
Category: `CWE-667: Improper Locking`

Code context:

```text
161: 	} else {
162: 		finished = func() {
163: 			cancel()
164: 			pm.remove(process)
165: 		}
166: 	}
167: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.