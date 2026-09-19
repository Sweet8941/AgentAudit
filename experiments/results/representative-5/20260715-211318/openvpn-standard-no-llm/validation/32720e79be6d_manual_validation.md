# Manual Validation Template

Finding: `32720e79be6d`
Location: `dev-tools/gerrit-send-mail.py:34`
Category: `SSRF`

Code context:

```text
31: 
32: def get_details(args):
33:     params = {"o": ["CURRENT_REVISION", "LABELS", "DETAILED_ACCOUNTS"]}
34:     r = requests.get(f"{args.url}/changes/{args.changeid}", params=params)
35:     print(r.url)
36:     json_txt = r.text.removeprefix(")]}'\n")
37:     json_data = json.loads(json_txt)
```

1. Identify source, propagation path, and sink.
2. Check sanitization, authorization, and runtime boundaries.
3. Build a minimal local reproduction using synthetic data.
4. Record whether the candidate is confirmed, refuted, or unresolved.