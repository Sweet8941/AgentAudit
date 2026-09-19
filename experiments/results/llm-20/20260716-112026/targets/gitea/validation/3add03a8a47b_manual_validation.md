# Manual Validation Template

Finding: `3add03a8a47b`
Location: `Dockerfile:62`
Category: `CWE-250: Execution with Unnecessary Privileges`

Code context:

```text
59: VOLUME ["/data"]
60: 
61: ENTRYPOINT ["/usr/bin/entrypoint"]
62: CMD ["/bin/s6-svscan", "/etc/s6"]
63: 
64: COPY docker/root /
65: COPY --from=build-env /go/src/code.gitea.io/gitea/gitea /app/gitea/gitea
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.