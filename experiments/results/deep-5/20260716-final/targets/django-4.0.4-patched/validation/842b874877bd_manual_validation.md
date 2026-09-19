# Manual Validation Template

Finding: `842b874877bd`
Location: `django/core/serializers/base.py:26`
Category: `Insecure Deserialization`

Code context:

```text
23:         return pickle.dumps(obj, self.protocol)
24: 
25:     def loads(self, data):
26:         return pickle.loads(data)
27: 
28: 
29: class SerializerDoesNotExist(KeyError):
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.