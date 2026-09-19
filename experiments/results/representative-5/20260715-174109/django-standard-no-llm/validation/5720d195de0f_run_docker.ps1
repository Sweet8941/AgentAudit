$ErrorActionPreference = 'Stop'
docker build -f .\5720d195de0f.Dockerfile -t agentaudit-validation-5720d195de0f .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-5720d195de0f