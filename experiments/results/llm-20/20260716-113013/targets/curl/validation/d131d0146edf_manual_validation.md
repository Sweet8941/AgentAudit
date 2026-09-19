# Manual Validation Template

Finding: `d131d0146edf`
Location: `include/curl/mprintf.h:54`
Category: `Buffer Overflow`

Code context:

```text
51:   CURL_TEMP_PRINTF(1, 0);
52: CURL_EXTERN int curl_mvfprintf(FILE *fd, const char *format, va_list args)
53:   CURL_TEMP_PRINTF(2, 0);
54: CURL_EXTERN int curl_mvsprintf(char *buffer, const char *format, va_list args)
55:   CURL_TEMP_PRINTF(2, 0);
56: CURL_EXTERN int curl_mvsnprintf(char *buffer, size_t maxlength,
57:                                 const char *format, va_list args)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.