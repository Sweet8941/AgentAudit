$ErrorActionPreference = 'Stop'
docker build -f .\af9e8e098d79.Dockerfile -t agentaudit-validation-af9e8e098d79 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-af9e8e098d79