# Manual Validation Template

Finding: `90dda1be7de8`
Location: `include/util_script.h:208`
Category: `Buffer Overflow`

Code context:

```text
205:  * @param buffer Empty when calling the function.  On output, if there was an
206:  *               error, the string that cause the error is stored here.
207:  * @param getsfunc Function to read the headers from.  This function should
208:                    act like gets()
209:  * @param getsfunc_data The place to read from
210:  * @param module_index The module index to be used for logging
211:  * @return HTTP_OK on success, HTTP_INTERNAL_SERVER_ERROR otherwise
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.