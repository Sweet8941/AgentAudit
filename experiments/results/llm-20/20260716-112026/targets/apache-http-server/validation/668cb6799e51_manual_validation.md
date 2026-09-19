# Manual Validation Template

Finding: `668cb6799e51`
Location: `include/util_script.h:192`
Category: `Buffer Overflow`

Code context:

```text
189:  * @param buffer Empty when calling the function.  On output, if there was an
190:  *               error, the string that cause the error is stored here.
191:  * @param getsfunc Function to read the headers from.  This function should
192:                    act like gets()
193:  * @param getsfunc_data The place to read from
194:  * @return HTTP_OK on success, HTTP_INTERNAL_SERVER_ERROR otherwise
195:  */
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.