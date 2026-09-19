$ErrorActionPreference = 'Stop'
docker build -f .\8bde85005597.Dockerfile -t agentaudit-validation-8bde85005597 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-8bde85005597