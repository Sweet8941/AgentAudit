# Secret Exposure Validation

Finding: `a523d9357bc5`
Location: `docs_src/security/tutorial005.py:16`

Observed snippet:

```text
SECRET_KEY = "***redacted***"
```

Checklist:

1. Confirm whether the value is a real credential or a placeholder.
2. Search commit history for the same token shape before rotating.
3. Rotate the credential if it was ever valid.
4. Move future secrets to environment variables or a secret manager.

Safety: this artifact never calls the credential or external services.