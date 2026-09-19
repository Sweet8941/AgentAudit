# Manual Validation Template

Finding: `e2628684b59a`
Location: `template/default/asset/js/public-home-stack.js:728`
Category: `Unsafe Evaluation`

Code context:

```text
725:                         $(".mac_hits").each(function (i) {
726:                             $type = $(".mac_hits").eq(i).attr('data-type');
727:                             if ($type != 'insert') {
728:                                 $('.' + $type).html(eval('(r.data.' + $type + ')'));
729:                             }
730:                         });
731:                     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.