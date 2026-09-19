$ErrorActionPreference = 'Stop'
docker build -f .\82fda7d1cb46.Dockerfile -t agentaudit-validation-82fda7d1cb46 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-82fda7d1cb46