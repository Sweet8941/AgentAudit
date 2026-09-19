$ErrorActionPreference = 'Stop'
docker build -f .\8c9ea3bc93ed.Dockerfile -t agentaudit-validation-8c9ea3bc93ed .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-8c9ea3bc93ed