$ErrorActionPreference = 'Stop'
docker build -f .\1e78d59b6965.Dockerfile -t agentaudit-validation-1e78d59b6965 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-1e78d59b6965