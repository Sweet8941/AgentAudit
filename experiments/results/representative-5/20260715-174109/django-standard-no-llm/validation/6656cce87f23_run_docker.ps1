$ErrorActionPreference = 'Stop'
docker build -f .\6656cce87f23.Dockerfile -t agentaudit-validation-6656cce87f23 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-6656cce87f23