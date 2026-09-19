# Manual Validation Template

Finding: `b013000c9f1d`
Location: `apps/lib/opt.c:1100`
Category: `Buffer Overflow`

Code context:

```text
1097:             *p++ = '*';
1098:         if (o->valtype != '-') {
1099:             *p++ = ' ';
1100:             p += strlen(strcpy(p, valtype2param(o)));
1101:         }
1102:         *p = ' ';
1103:         if ((int)(p - start) >= MAX_OPT_HELP_WIDTH) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.