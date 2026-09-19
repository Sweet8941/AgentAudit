# Manual Validation Template

Finding: `56eb0393ce0c`
Location: `src/openvpnserv/interactive.c:2095`
Category: `Buffer Overflow`

Code context:

```text
2092:             {
2093:                 addr_list[offset++] = ',';
2094:             }
2095:             strcpy(addr_list + offset, addresses[j]);
2096:             offset += strlen(addresses[j]);
2097:         }
2098: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.