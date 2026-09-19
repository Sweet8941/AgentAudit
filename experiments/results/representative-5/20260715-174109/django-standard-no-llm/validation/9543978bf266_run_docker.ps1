$ErrorActionPreference = 'Stop'
docker build -f .\9543978bf266.Dockerfile -t agentaudit-validation-9543978bf266 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9543978bf266