# Manual Validation Template

Finding: `7fc4c96c3d7f`
Location: `src/plugins/auth-pam/utils.c:82`
Category: `Buffer Overflow`

Code context:

```text
79:     while (scratch)
80:     {
81:         strncat(temp, searching, (size_t)(scratch - searching));
82:         strcat(temp, replacewith);
83: 
84:         searching = scratch + strlen(searchfor);
85:         scratch = strstr(searching, searchfor);
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.