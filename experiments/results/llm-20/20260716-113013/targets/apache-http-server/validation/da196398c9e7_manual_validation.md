# Manual Validation Template

Finding: `da196398c9e7`
Location: `include/util_script.h:198`
Category: `Buffer Overflow`

Code context:

```text
195:  */
196: AP_DECLARE(int) ap_scan_script_header_err_core(request_rec *r, char *buffer,
197:                                                int (*getsfunc) (char *, int, void *),
198:                                                void *getsfunc_data);
199: 
200: /**
201:  * Read headers output from a script, ensuring that the output is valid.  If
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.