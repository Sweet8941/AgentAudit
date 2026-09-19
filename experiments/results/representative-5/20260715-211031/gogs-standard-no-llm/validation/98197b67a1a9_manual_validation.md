# Manual Validation Template

Finding: `98197b67a1a9`
Location: `web/src/pages/user/SignIn.tsx:85`
Category: `Authentication Bypass`

Code context:

```text
82:           // (.focus() is a no-op while the field is inside a disabled fieldset).
83:           requestAnimationFrame(() => {
84:             if (focusField === "username") usernameRef.current?.focus();
85:             else if (focusField === "password") passwordRef.current?.focus();
86:           });
87:           return;
88:         }
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.