# Manual Validation Template

Finding: `8a371687be54`
Location: `src/openvpn/mudp.c:357`
Category: `Buffer Overflow`

Code context:

```text
354:     }
355:     else if (status & FILE_CLOSED)
356:     {
357:         strcat(buf, "FC/");
358:     }
359:     printf("IO %s\n", buf);
360: #endif /* ifdef MULTI_DEBUG_EVENT_LOOP */
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.