# Manual Validation Template

Finding: `2d071182a0c2`
Location: `modules/aaa/mod_authn_socache.c:276`
Category: `Buffer Overflow`

Code context:

```text
273:         char *slash = strrchr(r->uri, '/');
274:         new_context = apr_palloc(r->pool, slash - r->uri +
275:                                  strlen(r->server->server_hostname) + 1);
276:         strcpy(new_context, r->server->server_hostname);
277:         strncat(new_context, r->uri, slash - r->uri);
278:         context = new_context;
279:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.