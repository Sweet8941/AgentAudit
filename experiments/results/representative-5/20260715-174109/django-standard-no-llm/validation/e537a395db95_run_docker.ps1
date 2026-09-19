$ErrorActionPreference = 'Stop'
docker build -f .\e537a395db95.Dockerfile -t agentaudit-validation-e537a395db95 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-e537a395db95