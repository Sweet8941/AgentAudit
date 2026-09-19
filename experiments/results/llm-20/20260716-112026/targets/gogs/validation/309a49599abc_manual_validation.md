# Manual Validation Template

Finding: `309a49599abc`
Location: `internal/cryptoutil/sha1.go:13`
Category: `Weak Cryptography`

Code context:

```text
10: )
11: 
12: // SHA1 encodes string to hexadecimal of SHA1 checksum.
13: func SHA1(str string) string {
14: 	h := sha1.New()
15: 	_, _ = h.Write([]byte(str))
16: 	return hex.EncodeToString(h.Sum(nil))
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.