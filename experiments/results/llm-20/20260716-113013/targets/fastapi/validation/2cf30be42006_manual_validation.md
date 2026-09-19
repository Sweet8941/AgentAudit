# Manual Validation Template

Finding: `2cf30be42006`
Location: `docs_src/security/tutorial005.py:100`
Category: `JWT Misconfiguration`

Code context:

```text
97:     else:
98:         expire = datetime.utcnow() + timedelta(minutes=15)
99:     to_encode.update({"exp": expire})
100:     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
101:     return encoded_jwt
102: 
103: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.