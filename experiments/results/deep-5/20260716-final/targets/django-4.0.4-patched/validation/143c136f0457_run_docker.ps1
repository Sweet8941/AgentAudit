$ErrorActionPreference = 'Stop'
docker build -f .\143c136f0457.Dockerfile -t agentaudit-validation-143c136f0457 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-143c136f0457