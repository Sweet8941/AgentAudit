# Manual Validation Template

Finding: `751da3bd6b0a`
Location: `django/contrib/auth/hashers.py:665`
Category: `Weak Cryptography`

Code context:

```text
662: 
663:     def encode(self, password, salt):
664:         self._check_encode_args(password, salt)
665:         hash = hashlib.md5(force_bytes(salt) + force_bytes(password)).hexdigest()
666:         return "%s$%s$%s" % (self.algorithm, force_str(salt), hash)
667: 
668:     def decode(self, encoded):
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.