$ErrorActionPreference = 'Stop'
docker build -f .\73f8b9484f40.Dockerfile -t agentaudit-validation-73f8b9484f40 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-73f8b9484f40