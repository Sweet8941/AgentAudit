$ErrorActionPreference = 'Stop'
docker build -f .\f3e0b845e4ca.Dockerfile -t agentaudit-validation-f3e0b845e4ca .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f3e0b845e4ca