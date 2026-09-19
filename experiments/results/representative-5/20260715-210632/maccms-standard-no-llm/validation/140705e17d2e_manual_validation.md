# Manual Validation Template

Finding: `140705e17d2e`
Location: `thinkphp/library/think/console/output/Ask.php:187`
Category: `CWE-94: Improper Control of Generation of Code ('Code Injection')`

Code context:

```text
184:             }
185:         }
186: 
187:         shell_exec(sprintf('stty %s', $sttyMode));
188: 
189:         return $ret;
190:     }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.