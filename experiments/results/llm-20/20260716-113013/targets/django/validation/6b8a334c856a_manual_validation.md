# Manual Validation Template

Finding: `6b8a334c856a`
Location: `django/core/cache/backends/redis.py:27`
Category: `Insecure Deserialization`

Code context:

```text
24:         try:
25:             return int(data)
26:         except ValueError:
27:             return pickle.loads(data)
28: 
29: 
30: class RedisCacheClient:
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.