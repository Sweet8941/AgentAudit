# Manual Validation Template

Finding: `da61f7196219`
Location: `application/common/behavior/CsrfGuard.php:23`
Category: `Authentication Bypass`

Code context:

```text
20:         if (PHP_SAPI === 'cli') {
21:             return;
22:         }
23:         if (!defined('ENTRANCE') || ENTRANCE !== 'admin') {
24:             return;
25:         }
26: 
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.