$ErrorActionPreference = 'Stop'
docker build -f .\a0b32011a2ba.Dockerfile -t agentaudit-validation-a0b32011a2ba .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-a0b32011a2ba