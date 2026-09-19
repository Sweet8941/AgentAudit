$ErrorActionPreference = 'Stop'
docker build -f .\f6b4b28c68b7.Dockerfile -t agentaudit-validation-f6b4b28c68b7 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f6b4b28c68b7