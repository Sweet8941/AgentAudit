$ErrorActionPreference = 'Stop'
docker build -f .\0dfb0aa378c2.Dockerfile -t agentaudit-validation-0dfb0aa378c2 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0dfb0aa378c2