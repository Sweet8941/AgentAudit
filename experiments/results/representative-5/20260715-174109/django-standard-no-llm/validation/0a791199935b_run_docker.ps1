$ErrorActionPreference = 'Stop'
docker build -f .\0a791199935b.Dockerfile -t agentaudit-validation-0a791199935b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0a791199935b