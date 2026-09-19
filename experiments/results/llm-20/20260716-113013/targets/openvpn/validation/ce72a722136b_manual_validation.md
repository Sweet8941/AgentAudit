# Manual Validation Template

Finding: `ce72a722136b`
Location: `src/openvpn/init.c:1670`
Category: `Buffer Overflow`

Code context:

```text
1667:         CLEAR(local);
1668:         actual = &get_link_socket_info(c)->lsa->actual;
1669:         remote = actual->dest;
1670:         getsockname(c->c2.link_socket->sd, &local.addr.sa, &sa_len);
1671: #if ENABLE_IP_PKTINFO
1672:         if (!addr_defined(&local))
1673:         {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.