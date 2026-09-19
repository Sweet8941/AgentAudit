$ErrorActionPreference = 'Stop'
docker build -f .\f412cd56efbe.Dockerfile -t agentaudit-validation-f412cd56efbe .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f412cd56efbe