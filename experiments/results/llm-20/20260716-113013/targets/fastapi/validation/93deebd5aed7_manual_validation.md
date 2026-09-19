# Manual Validation Template

Finding: `93deebd5aed7`
Location: `docs_src/security/tutorial004.py:96`
Category: `JWT Misconfiguration`

Code context:

```text
93:         headers={"WWW-Authenticate": "Bearer"},
94:     )
95:     try:
96:         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
97:         username: str = payload.get("sub")
98:         if username is None:
99:             raise credentials_exception
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.