# Sandyaa Audit Report: Gogs-0.13.4-patched

- **Language**: Go
- **Role**: patched
- **Findings**: 7
- **Duration**: 40s
- **Model**: deepseek-chat

## VULN-001: Insecure Direct Object Reference (IDOR) in Admin API - AddTeamRepository and RemoveTeamRepository
- CWE: CWE-639
- Severity: medium
- File: internal/route/api/v1/admin/org_repo.go:18
- Verdict: LIKELY

## VULN-002: Insecure Direct Object Reference (IDOR) in Admin API - AddTeamMember and RemoveTeamMember
- CWE: CWE-639
- Severity: medium
- File: internal/route/api/v1/admin/org_team.go:36
- Verdict: LIKELY

## VULN-003: Insecure Direct Object Reference (IDOR) in Admin API - CreateRepo
- CWE: CWE-639
- Severity: medium
- File: internal/route/api/v1/admin/repo.go:14
- Verdict: LIKELY

## VULN-004: Insecure Direct Object Reference (IDOR) in Admin API - CreateOrg
- CWE: CWE-639
- Severity: medium
- File: internal/route/api/v1/admin/org.go:14
- Verdict: LIKELY

## VULN-005: Insecure Direct Object Reference (IDOR) in Admin API - EditUser
- CWE: CWE-639
- Severity: high
- File: internal/route/api/v1/admin/user.go:68
- Verdict: LIKELY

## VULN-006: Insecure Direct Object Reference (IDOR) in Admin API - CreateUser
- CWE: CWE-639
- Severity: high
- File: internal/route/api/v1/admin/user.go:42
- Verdict: LIKELY

## VULN-007: Insecure Direct Object Reference (IDOR) in Admin API - ListTeamMembers
- CWE: CWE-639
- Severity: medium
- File: internal/route/api/v1/admin/org_team.go:52
- Verdict: LIKELY
