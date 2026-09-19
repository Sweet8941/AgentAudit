# Manual Validation Template

Finding: `5ddf85ba09bf`
Location: `src/openvpn/manage.c:2219`
Category: `Buffer Overflow`

Code context:

```text
2216: {
2217:     struct user_pass up;
2218:     CLEAR(up);
2219:     strcpy(up.username, "tunmethod");
2220:     management_query_user_pass(management, &up, "PERSIST_TUN_ACTION",
2221:                                GET_USER_PASS_NEED_OK, (void *) 0);
2222:     if (!strcmp("NOACTION", up.password))
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.