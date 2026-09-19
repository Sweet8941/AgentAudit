# Manual Validation Template

Finding: `361b747fbfb7`
Location: `src/openvpn/route.c:3119`
Category: `Buffer Overflow`

Code context:

```text
3116:     ASSERT(inet_pton(AF_INET6, "fe80::ad", &rgi6->addrs->addr_ipv6) == 1);
3117:     rgi6->addrs->netbits_ipv6 = 64;
3118:     rgi6->flags = RGI_ADDR_DEFINED | RGI_IFACE_DEFINED;
3119:     strcpy(rgi6->iface, "android-gw");
3120: }
3121: 
3122: #elif defined(TARGET_LINUX)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.