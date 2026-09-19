$ErrorActionPreference = 'Stop'
docker build -f .\159b1acd5e69.Dockerfile -t agentaudit-validation-159b1acd5e69 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-159b1acd5e69