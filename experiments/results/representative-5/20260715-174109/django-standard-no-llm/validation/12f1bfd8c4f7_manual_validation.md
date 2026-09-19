# Manual Validation Template

Finding: `12f1bfd8c4f7`
Location: `scripts/manage_translations.py:75`
Category: `SSRF`

Code context:

```text
72:     url = f"https://rest.api.transifex.com/{endpoint}"
73:     if verbosity > 2:
74:         print(f"\n>>> GET {url=} {params=}")
75:     response = requests.get(url, headers=headers, params=params)
76:     if verbosity > 2:
77:         print(f">>>> GET {response=}\n")
78:     response.raise_for_status()
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.