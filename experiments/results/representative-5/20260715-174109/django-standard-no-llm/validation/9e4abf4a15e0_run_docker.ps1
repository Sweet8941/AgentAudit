$ErrorActionPreference = 'Stop'
docker build -f .\9e4abf4a15e0.Dockerfile -t agentaudit-validation-9e4abf4a15e0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9e4abf4a15e0