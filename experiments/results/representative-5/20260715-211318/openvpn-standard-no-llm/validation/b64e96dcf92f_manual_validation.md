# Manual Validation Template

Finding: `b64e96dcf92f`
Location: `src/openvpn/init.c:1607`
Category: `Buffer Overflow`

Code context:

```text
1604:         CLEAR(local);
1605:         actual = &get_link_socket_info(c)->lsa->actual;
1606:         remote = actual->dest;
1607:         getsockname(c->c2.link_sockets[0]->sd, &local.addr.sa, &sa_len);
1608: #if ENABLE_IP_PKTINFO
1609:         if (!addr_defined(&local))
1610:         {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.