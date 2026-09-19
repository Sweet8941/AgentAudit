$ErrorActionPreference = 'Stop'
docker build -f .\f3409ff6455c.Dockerfile -t agentaudit-validation-f3409ff6455c .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f3409ff6455c