# Manual Validation Template

Finding: `91c3ae73f709`
Location: `application/common/behavior/RequestSecurity.php:25`
Category: `Authentication Bypass`

Code context:

```text
22:             if (ENTRANCE === 'install') {
23:                 return;
24:             }
25:             if (ENTRANCE === 'admin') {
26:                 $adminOn = isset($app['security_xss_admin']) && (string)$app['security_xss_admin'] === '1';
27:                 if (!$adminOn) {
28:                     return;
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.