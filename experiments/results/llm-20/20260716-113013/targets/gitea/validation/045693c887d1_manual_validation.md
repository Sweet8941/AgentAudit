# Manual Validation Template

Finding: `045693c887d1`
Location: `modules/process/manager.go:159`
Category: `CWE-667: Improper Locking`

Code context:

```text
156: 		finished = func() {
157: 			cancel()
158: 			pm.remove(process)
159: 			pprof.SetGoroutineLabels(ctx)
160: 		}
161: 	} else {
162: 		finished = func() {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.