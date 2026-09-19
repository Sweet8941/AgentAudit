# Manual Validation Template

Finding: `02e294ce3224`
Location: `django/core/cache/backends/locmem.py:42`
Category: `Insecure Deserialization`

Code context:

```text
39:                 return default
40:             pickled = self._cache[key]
41:             self._cache.move_to_end(key, last=False)
42:         return pickle.loads(pickled)
43: 
44:     def _set(self, key, value, timeout=DEFAULT_TIMEOUT):
45:         if len(self._cache) >= self._max_entries:
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.