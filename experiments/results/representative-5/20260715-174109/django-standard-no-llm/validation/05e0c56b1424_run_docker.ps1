$ErrorActionPreference = 'Stop'
docker build -f .\05e0c56b1424.Dockerfile -t agentaudit-validation-05e0c56b1424 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-05e0c56b1424