# Manual Validation Template

Finding: `3d8c113706a7`
Location: `lib/content_encoding.c:893`
Category: `Buffer Overflow`

Code context:

```text
890:     for(cep = encodings; *cep; cep++) {
891:       ce = *cep;
892:       if(!strcasecompare(ce->name, CONTENT_ENCODING_DEFAULT)) {
893:         strcpy(p, ce->name);
894:         p += strlen(p);
895:         *p++ = ',';
896:         *p++ = ' ';
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.