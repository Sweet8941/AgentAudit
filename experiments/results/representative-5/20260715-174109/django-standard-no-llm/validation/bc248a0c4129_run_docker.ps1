$ErrorActionPreference = 'Stop'
docker build -f .\bc248a0c4129.Dockerfile -t agentaudit-validation-bc248a0c4129 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-bc248a0c4129