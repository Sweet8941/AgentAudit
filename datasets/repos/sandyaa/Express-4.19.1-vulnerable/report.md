# Sandyaa Audit Report: Express-4.19.1-vulnerable

- **Language**: JavaScript
- **Role**: vulnerable
- **Findings**: 9
- **Duration**: 33s
- **Model**: deepseek-chat

## VULN-001: Prototype Pollution via qs.parse in query middleware
- CWE: CWE-1321
- Severity: high
- File: lib/middleware/query.js:30
- Verdict: CONFIRMED

## VULN-002: Insecure Direct Object Reference (IDOR) in route-middleware example
- CWE: CWE-639
- Severity: high
- File: examples/route-middleware/index.js:37
- Verdict: CONFIRMED

## VULN-003: Insecure Direct Object Reference (IDOR) in resource example
- CWE: CWE-639
- Severity: high
- File: examples/resource/index.js:37
- Verdict: CONFIRMED

## VULN-004: Insecure Direct Object Reference (IDOR) in route-separation example
- CWE: CWE-639
- Severity: high
- File: examples/route-separation/user.js:17
- Verdict: CONFIRMED

## VULN-005: Cross-Site Scripting (XSS) in resource example range handler
- CWE: CWE-79
- Severity: medium
- File: examples/resource/index.js:48
- Verdict: CONFIRMED

## VULN-007: Hardcoded Secret in session configuration
- CWE: CWE-798
- Severity: medium
- File: examples/auth/index.js:19
- Verdict: LIKELY

## VULN-008: Hardcoded Secret in cookie-session configuration
- CWE: CWE-798
- Severity: medium
- File: examples/cookie-sessions/index.js:10
- Verdict: LIKELY

## VULN-009: Hardcoded Secret in session configuration (index.js)
- CWE: CWE-798
- Severity: medium
- File: examples/session/index.js:14
- Verdict: LIKELY

## VULN-010: Hardcoded Secret in session configuration (redis.js)
- CWE: CWE-798
- Severity: medium
- File: examples/session/redis.js:20
- Verdict: LIKELY
