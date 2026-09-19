# Manual Validation Template

Finding: `da45289686fd`
Location: `docs_src/security/tutorial004.py:22`
Category: `CWE-798: Use of Hard-coded Credentials`

Code context:

```text
19:         "username": "johndoe",
20:         "full_name": "John Doe",
21:         "email": "johndoe@example.com",
22:         "hashed_password": "$2b$12$EixZaYVK1fsbw1ZfbX3OXePaWxn96p36WQoeG6Lruj3vjPGga31lW",
23:         "disabled": False,
24:     }
25: }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.