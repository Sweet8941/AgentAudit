$ErrorActionPreference = 'Stop'
docker build -f .\1830c72c83fc.Dockerfile -t agentaudit-validation-1830c72c83fc .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-1830c72c83fc