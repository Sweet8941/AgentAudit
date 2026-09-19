$ErrorActionPreference = 'Stop'
docker build -f .\ed77a6149155.Dockerfile -t agentaudit-validation-ed77a6149155 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ed77a6149155