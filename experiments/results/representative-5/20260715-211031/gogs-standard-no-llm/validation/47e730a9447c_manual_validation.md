# Manual Validation Template

Finding: `47e730a9447c`
Location: `web/src/pages/user/SignUp.tsx:98`
Category: `Authentication Bypass`

Code context:

```text
95:           requestAnimationFrame(() => {
96:             if (focusField === "userName") userNameRef.current?.focus();
97:             else if (focusField === "email") emailRef.current?.focus();
98:             else if (focusField === "password") passwordRef.current?.focus();
99:             else if (focusField === "confirmPassword") confirmPasswordRef.current?.focus();
100:             else if (focusField === "captcha") captchaRef.current?.focus();
101:           });
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.