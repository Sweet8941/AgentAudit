# Manual Validation Template

Finding: `e758a3ec9785`
Location: `src/openvpn/route.c:3099`
Category: `Buffer Overflow`

Code context:

```text
3096: 
3097:     rgi->gateway.addr = 127 << 24 | 'd' << 16 | 'g' << 8 | 'w';
3098:     rgi->flags = RGI_ADDR_DEFINED | RGI_IFACE_DEFINED;
3099:     strcpy(rgi->iface, "android-gw");
3100: 
3101:     /* Skip scanning/fetching interface from loopback interface we do
3102:      * normally on Linux.
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.