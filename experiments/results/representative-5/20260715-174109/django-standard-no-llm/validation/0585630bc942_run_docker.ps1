$ErrorActionPreference = 'Stop'
docker build -f .\0585630bc942.Dockerfile -t agentaudit-validation-0585630bc942 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0585630bc942