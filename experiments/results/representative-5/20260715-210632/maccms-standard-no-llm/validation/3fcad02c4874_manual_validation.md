# Manual Validation Template

Finding: `3fcad02c4874`
Location: `template/default/asset/js/public-home-stack.js:1084`
Category: `Unsafe Evaluation`

Code context:

```text
1081:                 } else {
1082:                     jsonstr = '{log:[{"name":"' + name + '","link":"' + link + '","pic":"' + pic + '"}]}';
1083:                 }
1084:                 this.Json = eval(jsonstr);
1085:                 MAC.Cookie.Set('mac_history', jsonstr, this.Days);
1086:             },
1087:             'Clear': function () {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.