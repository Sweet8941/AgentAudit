$ErrorActionPreference = 'Stop'
docker build -f .\5d765bb86d2b.Dockerfile -t agentaudit-validation-5d765bb86d2b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-5d765bb86d2b