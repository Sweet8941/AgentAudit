$ErrorActionPreference = 'Stop'
docker build -f .\1825f5392689.Dockerfile -t agentaudit-validation-1825f5392689 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-1825f5392689