$ErrorActionPreference = 'Stop'
docker build -f .\933cfe0d5630.Dockerfile -t agentaudit-validation-933cfe0d5630 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-933cfe0d5630