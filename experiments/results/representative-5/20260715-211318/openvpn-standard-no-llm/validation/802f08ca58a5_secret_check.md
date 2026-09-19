# Secret Exposure Validation

Finding: `802f08ca58a5`
Location: `sample/sample-plugins/keying-material-exporter-demo/README:53`

Observed snippet:

```text
key:  REDACTED
```

Checklist:

1. Confirm whether the value is a real credential or a placeholder.
2. Search commit history for the same token shape before rotating.
3. Rotate the credential if it was ever valid.
4. Move future secrets to environment variables or a secret manager.

Safety: this artifact never calls the credential or external services.