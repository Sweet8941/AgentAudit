$ErrorActionPreference = 'Stop'
docker build -f .\115fcdd12bf3.Dockerfile -t agentaudit-validation-115fcdd12bf3 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-115fcdd12bf3