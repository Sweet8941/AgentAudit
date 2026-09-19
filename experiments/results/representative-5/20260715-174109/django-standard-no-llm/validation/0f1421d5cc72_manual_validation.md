# Manual Validation Template

Finding: `0f1421d5cc72`
Location: `django/db/backends/sqlite3/_functions.py:460`
Category: `Weak Cryptography`

Code context:

```text
457: def _sqlite_sha1(text):
458:     if text is None:
459:         return None
460:     return sha1(text.encode()).hexdigest()
461: 
462: 
463: def _sqlite_sha224(text):
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.