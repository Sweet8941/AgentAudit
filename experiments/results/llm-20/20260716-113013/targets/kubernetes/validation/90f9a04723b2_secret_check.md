# Secret Exposure Validation

Finding: `90f9a04723b2`
Location: `cmd/kubeadm/app/apis/kubeadm/v1beta4/doc.go:183`

Observed snippet:

```text
certificateKey: "***redacted***"
```

Checklist:

1. Confirm whether the value is a real credential or a placeholder.
2. Search commit history for the same token shape before rotating.
3. Rotate the credential if it was ever valid.
4. Move future secrets to environment variables or a secret manager.

Safety: this artifact never calls the credential or external services.