$ErrorActionPreference = 'Stop'
docker build -f .\fc4c21b1de55.Dockerfile -t agentaudit-validation-fc4c21b1de55 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-fc4c21b1de55