# Manual Validation Template

Finding: `1a9a1a2293cb`
Location: `src/openvpn/manage.c:2396`
Category: `Buffer Overflow`

Code context:

```text
2393: {
2394:     struct user_pass up;
2395:     CLEAR(up);
2396:     strcpy(up.username, "tunmethod");
2397:     management_query_user_pass(management, &up, "PERSIST_TUN_ACTION", GET_USER_PASS_NEED_OK,
2398:                                (void *)0);
2399:     if (!strcmp("NOACTION", up.password))
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.