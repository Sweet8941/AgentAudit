# Manual Validation Template

Finding: `cf4e6d571f24`
Location: `include/util_script.h:214`
Category: `Buffer Overflow`

Code context:

```text
211:  * @return HTTP_OK on success, HTTP_INTERNAL_SERVER_ERROR otherwise
212:  */
213: AP_DECLARE(int) ap_scan_script_header_err_core_ex(request_rec *r, char *buffer,
214:                                         int (*getsfunc) (char *, int, void *),
215:                                         void *getsfunc_data, int module_index);
216: 
217: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.