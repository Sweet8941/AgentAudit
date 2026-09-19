# Secret Exposure Validation

Finding: `4dbf9b203e8a`
Location: `builtin/credential/cert/test-fixtures/testcakey1.pem:1`

Observed snippet:

```text
REDACTED
```

Checklist:

1. Confirm whether the value is a real credential or a placeholder.
2. Search commit history for the same token shape before rotating.
3. Rotate the credential if it was ever valid.
4. Move future secrets to environment variables or a secret manager.

Safety: this artifact never calls the credential or external services.