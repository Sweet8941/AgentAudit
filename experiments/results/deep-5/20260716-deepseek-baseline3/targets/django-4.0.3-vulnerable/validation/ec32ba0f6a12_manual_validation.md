# Manual Validation Template

Finding: `ec32ba0f6a12`
Location: `django/contrib/auth/hashers.py:676`
Category: `Bandit B324`

Code context:

```text
673: 
674:     def encode(self, password, salt):
675:         self._check_encode_args(password, salt)
676:         hash = hashlib.md5((salt + password).encode()).hexdigest()
677:         return "%s$%s$%s" % (self.algorithm, salt, hash)
678: 
679:     def decode(self, encoded):
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.