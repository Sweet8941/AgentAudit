# Manual Validation Template

Finding: `3c9184d2f65f`
Location: `thinkphp/library/think/Process.php:1049`
Category: `CWE-200: Exposure of Sensitive Information to an Unauthorized Actor`

Code context:

```text
1046:         }
1047: 
1048:         ob_start();
1049:         phpinfo(INFO_GENERAL);
1050: 
1051:         return self::$sigchild = false !== strpos(ob_get_clean(), '--enable-sigchild');
1052:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.