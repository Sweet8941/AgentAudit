# Manual Validation Template

Finding: `a0796e8429fd`
Location: `static/js/home.js:236`
Category: `Unsafe Evaluation`

Code context:

```text
233:                     $(".mac_hits").each(function(i){
234:                         $type = $(".mac_hits").eq(i).attr('data-type');
235:                         if($type != 'insert'){
236:                             $('.'+$type).html(eval('(r.data.' + $type + ')'));
237:                         }
238:                     });
239:                 }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.