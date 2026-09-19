# Manual Validation Template

Finding: `fb6d515c0b65`
Location: `template/default/asset/js/user-home-stack.js:731`
Category: `Unsafe Evaluation`

Code context:

```text
728:                         $(".mac_hits").each(function (i) {
729:                             $type = $(".mac_hits").eq(i).attr('data-type');
730:                             if ($type != 'insert') {
731:                                 $('.' + $type).html(eval('(r.data.' + $type + ')'));
732:                             }
733:                         });
734:                     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.