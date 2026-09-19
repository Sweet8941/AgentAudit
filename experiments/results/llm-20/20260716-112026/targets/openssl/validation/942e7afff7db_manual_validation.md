# Manual Validation Template

Finding: `942e7afff7db`
Location: `apps/lib/opt.c:1095`
Category: `Buffer Overflow`

Code context:

```text
1092:         if (!doingparams)
1093:             *p++ = '-';
1094:         if (o->name[0])
1095:             p += strlen(strcpy(p, o->name));
1096:         else
1097:             *p++ = '*';
1098:         if (o->valtype != '-') {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.