# Manual Validation Template

Finding: `46906f4bc45a`
Location: `thinkphp/library/think/Validate.php:919`
Category: `Unsafe Evaluation`

Code context:

```text
916:      */
917:     protected function behavior($value, $rule, $data)
918:     {
919:         return Hook::exec($rule, '', $data);
920:     }
921: 
922:     /**
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.