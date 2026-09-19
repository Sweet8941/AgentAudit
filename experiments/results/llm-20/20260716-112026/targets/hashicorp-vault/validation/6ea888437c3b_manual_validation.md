# Manual Validation Template

Finding: `6ea888437c3b`
Location: `.github/workflows/build.yml:130`
Category: `CWE-250: Execution with Unnecessary Privileges`

Code context:

```text
127:       package-name: ${{ needs.product-metadata.outputs.package-name }}
128:       web-ui-cache-key: ${{ needs.build-ui.outputs.cache-key }}
129:       vault-version: ${{ needs.product-metadata.outputs.vault-version }}
130:     secrets: inherit
131: 
132:   build-linux:
133:     name: Linux
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.