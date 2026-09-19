# Sandyaa Audit Report: Gogs-0.13.3-vulnerable

- **Language**: Go
- **Role**: vulnerable
- **Findings**: 23
- **Duration**: 84s
- **Model**: deepseek-chat

## VULN-001: Admin API CreateUser allows setting arbitrary login source without validation
- CWE: CWE-284
- Severity: high
- File: internal/route/api/v1/admin/user.go:40
- Verdict: CONFIRMED

## VULN-002: Admin API EditUser allows changing login source without validation
- CWE: CWE-284
- Severity: high
- File: internal/route/api/v1/admin/user.go:70
- Verdict: CONFIRMED

## VULN-003: Admin Web NewUserPost allows setting arbitrary login source without validation
- CWE: CWE-284
- Severity: high
- File: internal/route/admin/users.go:60
- Verdict: CONFIRMED

## VULN-005: Admin API CreateTeam does not validate team name or permission
- CWE: CWE-20
- Severity: medium
- File: internal/route/api/v1/admin/org_team.go:22
- Verdict: LIKELY

## VULN-006: Admin API AddTeamMember does not validate user membership
- CWE: CWE-862
- Severity: medium
- File: internal/route/api/v1/admin/org_team.go:35
- Verdict: LIKELY

## VULN-007: Admin API RemoveTeamMember does not validate user membership
- CWE: CWE-862
- Severity: medium
- File: internal/route/api/v1/admin/org_team.go:44
- Verdict: LIKELY

## VULN-008: Admin API AddTeamRepository does not validate repository ownership
- CWE: CWE-862
- Severity: medium
- File: internal/route/api/v1/admin/org_repo.go:18
- Verdict: LIKELY

## VULN-009: Admin API RemoveTeamRepository does not validate repository ownership
- CWE: CWE-862
- Severity: medium
- File: internal/route/api/v1/admin/org_repo.go:26
- Verdict: LIKELY

## VULN-010: Admin API CreateRepo does not validate repository name or owner
- CWE: CWE-20
- Severity: medium
- File: internal/route/api/v1/admin/repo.go:14
- Verdict: LIKELY

## VULN-011: Admin Web DeleteRepo does not validate repository ownership
- CWE: CWE-862
- Severity: medium
- File: internal/route/admin/repos.go:60
- Verdict: LIKELY

## VULN-012: Admin Web DeleteNotices does not validate notice IDs
- CWE: CWE-20
- Severity: low
- File: internal/route/admin/notice.go:35
- Verdict: LIKELY

## VULN-013: Admin Web EmptyNotices does not validate admin permission
- CWE: CWE-862
- Severity: low
- File: internal/route/admin/notice.go:48
- Verdict: LIKELY

## VULN-014: API GetRawFile does not validate repository access for private repos
- CWE: CWE-862
- Severity: high
- File: internal/route/api/v1/repo/file.go:14
- Verdict: LIKELY

## VULN-015: API GetArchive does not validate repository access for private repos
- CWE: CWE-862
- Severity: high
- File: internal/route/api/v1/repo/file.go:24
- Verdict: LIKELY

## VULN-016: API GetEditorconfig does not validate repository access for private repos
- CWE: CWE-862
- Severity: high
- File: internal/route/api/v1/repo/file.go:34
- Verdict: LIKELY

## VULN-017: API RepoGitBlob does not validate repository access for private repos
- CWE: CWE-862
- Severity: high
- File: internal/route/api/v1/repo/blob.go:14
- Verdict: LIKELY

## VULN-018: API Markdown and MarkdownRaw do not validate user input
- CWE: CWE-20
- Severity: medium
- File: internal/route/api/v1/misc/markdown.go:12
- Verdict: LIKELY

## VULN-019: API MarkdownRaw does not validate user input
- CWE: CWE-20
- Severity: medium
- File: internal/route/api/v1/misc/markdown.go:18
- Verdict: LIKELY

## VULN-020: API CreateOrgForUser does not validate organization name
- CWE: CWE-20
- Severity: medium
- File: internal/route/api/v1/org/org.go:16
- Verdict: LIKELY

## VULN-021: API ListMyOrgs does not validate user authentication
- CWE: CWE-862
- Severity: medium
- File: internal/route/api/v1/org/org.go:52
- Verdict: LIKELY

## VULN-022: API CreateMyOrg does not validate organization name
- CWE: CWE-20
- Severity: medium
- File: internal/route/api/v1/org/org.go:56
- Verdict: LIKELY

## VULN-023: API ListUserOrgs does not validate user existence
- CWE: CWE-20
- Severity: low
- File: internal/route/api/v1/org/org.go:60
- Verdict: LIKELY

## VULN-024: API GetOrg does not validate organization existence
- CWE: CWE-20
- Severity: low
- File: internal/route/api/v1/org/org.go:66
- Verdict: LIKELY
