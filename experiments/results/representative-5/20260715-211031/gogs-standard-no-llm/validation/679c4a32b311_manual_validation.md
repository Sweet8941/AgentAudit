# Manual Validation Template

Finding: `679c4a32b311`
Location: `internal/cryptox/sha.go:10`
Category: `Weak Cryptography`

Code context:

```text
7: )
8: 
9: // SHA1 encodes string to hexadecimal of SHA1 checksum.
10: func SHA1(str string) string {
11: 	h := sha1.New()
12: 	_, _ = h.Write([]byte(str))
13: 	return hex.EncodeToString(h.Sum(nil))
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.