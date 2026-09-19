# Manual Validation Template

Finding: `0a993316407b`
Location: `template/default/asset/js/public-home-stack.js:1026`
Category: `Unsafe Evaluation`

Code context:

```text
1023:                 } else {
1024:                     var jsonstr = MAC.Cookie.Get('mac_history');
1025:                     if (jsonstr != undefined) {
1026:                         jsondata = eval(jsonstr);
1027:                     }
1028:                 }
1029: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.