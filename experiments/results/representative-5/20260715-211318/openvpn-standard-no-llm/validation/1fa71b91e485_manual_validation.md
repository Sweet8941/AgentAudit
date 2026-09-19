# Manual Validation Template

Finding: `1fa71b91e485`
Location: `sample/sample-plugins/client-connect/sample-client-connect.c:63`
Category: `Integer Overflow`

Code context:

```text
60: 
61: struct plugin_context
62: {
63:     int verb; /* logging verbosity */
64: };
65: 
66: /* this is used for the CLIENT_CONNECT_V2 async/deferred handler
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.