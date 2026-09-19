# Manual Validation Template

Finding: `69f614f7016a`
Location: `docs_src/security/tutorial004.py:85`
Category: `JWT Misconfiguration`

Code context:

```text
82:     else:
83:         expire = datetime.utcnow() + timedelta(minutes=15)
84:     to_encode.update({"exp": expire})
85:     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
86:     return encoded_jwt
87: 
88: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.