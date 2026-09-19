# Manual Validation Template

Finding: `73358c900b3b`
Location: `django/core/cache/backends/db.py:96`
Category: `Insecure Deserialization`

Code context:

```text
93:                 expired_keys.append(key)
94:             else:
95:                 value = connection.ops.process_clob(value)
96:                 value = pickle.loads(base64.b64decode(value.encode()))
97:                 result[key_map.get(key)] = value
98:         self._base_delete_many(expired_keys)
99:         return result
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.