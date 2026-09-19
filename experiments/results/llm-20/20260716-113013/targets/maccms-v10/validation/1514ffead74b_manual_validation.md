# Manual Validation Template

Finding: `1514ffead74b`
Location: `static/js/admin_common.js:488`
Category: `Unsafe Evaluation`

Code context:

```text
485:     var reg = new RegExp("(^|&)"+ name +"=([^&]*)(&|$)");
486:     var tmp = name + "=" + value;
487:     if(url.match(reg) != null) {
488:         newUrl= url.replace(eval(reg),'&'+tmp + '&');
489:     }
490:     else {
491:         if(url.match("[\?]")) {
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.