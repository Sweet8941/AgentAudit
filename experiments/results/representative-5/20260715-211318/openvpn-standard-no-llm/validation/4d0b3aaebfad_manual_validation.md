# Manual Validation Template

Finding: `4d0b3aaebfad`
Location: `src/openvpn/options_parse.c:249`
Category: `Buffer Overflow`

Code context:

```text
246:         bool status = buf_parse(is->u.multiline, '\n', line, size);
247:         if ((int)strlen(line) + 1 < size)
248:         {
249:             strcat(line, "\n");
250:         }
251:         return status;
252:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.