# Manual Validation Template

Finding: `12e3c1878f19`
Location: `src/openvpnserv/interactive.c:2769`
Category: `Buffer Overflow`

Code context:

```text
2766:             {
2767:                 *pos++ = ';';
2768:             }
2769:             strcpy(pos, addresses[i]);
2770:             pos += strlen(pos);
2771:         }
2772: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.