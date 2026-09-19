$ErrorActionPreference = 'Stop'
docker build -f .\558a13e7eeb0.Dockerfile -t agentaudit-validation-558a13e7eeb0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-558a13e7eeb0