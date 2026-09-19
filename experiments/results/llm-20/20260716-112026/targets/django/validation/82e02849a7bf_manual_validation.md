# Manual Validation Template

Finding: `82e02849a7bf`
Location: `django/core/cache/backends/db.py:95`
Category: `Insecure Deserialization`

Code context:

```text
92:                 expired_keys.append(key)
93:             else:
94:                 value = connection.ops.process_clob(value)
95:                 value = pickle.loads(base64.b64decode(value.encode()))
96:                 result[key_map.get(key)] = value
97:         self._base_delete_many(expired_keys)
98:         return result
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.