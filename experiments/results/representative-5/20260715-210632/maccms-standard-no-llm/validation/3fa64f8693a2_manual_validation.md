# Manual Validation Template

Finding: `3fa64f8693a2`
Location: `thinkphp/library/think/view/driver/Php.php:95`
Category: `Unsafe Evaluation`

Code context:

```text
92:         $this->content = $content;
93: 
94:         extract($data, EXTR_OVERWRITE);
95:         eval('?>' . $this->content);
96:     }
97: 
98:     /**
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.