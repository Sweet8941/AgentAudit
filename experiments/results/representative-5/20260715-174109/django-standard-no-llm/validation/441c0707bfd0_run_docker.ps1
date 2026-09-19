$ErrorActionPreference = 'Stop'
docker build -f .\441c0707bfd0.Dockerfile -t agentaudit-validation-441c0707bfd0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-441c0707bfd0