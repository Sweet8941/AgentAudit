# Secret Exposure Validation

Finding: `8e02f4fd77b9`
Location: `scripts/pr_quality/check_pr.py:465`

Observed snippet:

```text
token, REDACTED 
```

Checklist:

1. Confirm whether the value is a real credential or a placeholder.
2. Search commit history for the same token shape before rotating.
3. Rotate the credential if it was ever valid.
4. Move future secrets to environment variables or a secret manager.

Safety: this artifact never calls the credential or external services.