# Manual Validation Template

Finding: `3cb8b0485dc8`
Location: `django/core/cache/backends/locmem.py:72`
Category: `Insecure Deserialization`

Code context:

```text
69:                 self._delete(key)
70:                 raise ValueError("Key '%s' not found" % key)
71:             pickled = self._cache[key]
72:             value = pickle.loads(pickled)
73:             new_value = value + delta
74:             pickled = pickle.dumps(new_value, self.pickle_protocol)
75:             self._cache[key] = pickled
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.