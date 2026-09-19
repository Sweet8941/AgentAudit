$ErrorActionPreference = 'Stop'
docker build -f .\f176aa51b65a.Dockerfile -t agentaudit-validation-f176aa51b65a .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f176aa51b65a