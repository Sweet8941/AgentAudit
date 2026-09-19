# Manual Validation Template

Finding: `6ce4c07e8537`
Location: `django/contrib/auth/hashers.py:727`
Category: `Bandit B324`

Code context:

```text
724:     def encode(self, password, salt):
725:         if salt != "":
726:             raise ValueError("salt must be empty.")
727:         hash = hashlib.sha1(password.encode()).hexdigest()
728:         return "sha1$$%s" % hash
729: 
730:     def decode(self, encoded):
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.