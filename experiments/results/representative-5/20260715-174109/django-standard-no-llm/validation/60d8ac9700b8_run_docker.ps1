$ErrorActionPreference = 'Stop'
docker build -f .\60d8ac9700b8.Dockerfile -t agentaudit-validation-60d8ac9700b8 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-60d8ac9700b8