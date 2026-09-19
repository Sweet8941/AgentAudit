# Manual Validation Template

Finding: `afaef1a2a4d6`
Location: `application/common/behavior/CsrfGuard.php:93`
Category: `Authentication Bypass`

Code context:

```text
90:                 return $p !== '';
91:             }));
92:         }
93:         if (defined('ENTRANCE') && ENTRANCE === 'admin' && count($parts) === 2) {
94:             array_unshift($parts, 'admin');
95:         }
96:         $m = (string)($parts[0] ?? '');
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.