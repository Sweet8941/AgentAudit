$ErrorActionPreference = 'Stop'
docker build -f .\6196d35559f0.Dockerfile -t agentaudit-validation-6196d35559f0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-6196d35559f0