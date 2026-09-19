# Secret Exposure Validation

Finding: `056602532be1`
Location: `src/openvpn/crypto.c:1923`

Observed snippet:

```text
const char *secret = "***redacted***";
```

Checklist:

1. Confirm whether the value is a real credential or a placeholder.
2. Search commit history for the same token shape before rotating.
3. Rotate the credential if it was ever valid.
4. Move future secrets to environment variables or a secret manager.

Safety: this artifact never calls the credential or external services.