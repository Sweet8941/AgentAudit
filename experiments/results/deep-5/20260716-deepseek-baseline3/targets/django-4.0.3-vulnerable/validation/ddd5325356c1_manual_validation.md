# Manual Validation Template

Finding: `ddd5325356c1`
Location: `django/contrib/auth/hashers.py:634`
Category: `Bandit B324`

Code context:

```text
631: 
632:     def encode(self, password, salt):
633:         self._check_encode_args(password, salt)
634:         hash = hashlib.sha1((salt + password).encode()).hexdigest()
635:         return "%s$%s$%s" % (self.algorithm, salt, hash)
636: 
637:     def decode(self, encoded):
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.