$ErrorActionPreference = 'Stop'
docker build -f .\26e9df84f761.Dockerfile -t agentaudit-validation-26e9df84f761 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-26e9df84f761