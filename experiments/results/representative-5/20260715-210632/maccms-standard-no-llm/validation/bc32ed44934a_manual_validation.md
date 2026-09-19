# Manual Validation Template

Finding: `bc32ed44934a`
Location: `template/default/asset/js/user-home-stack.js:1087`
Category: `Unsafe Evaluation`

Code context:

```text
1084:                 } else {
1085:                     jsonstr = '{log:[{"name":"' + name + '","link":"' + link + '","pic":"' + pic + '"}]}';
1086:                 }
1087:                 this.Json = eval(jsonstr);
1088:                 MAC.Cookie.Set('mac_history', jsonstr, this.Days);
1089:             },
1090:             'Clear': function () {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.