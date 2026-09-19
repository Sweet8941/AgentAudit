$ErrorActionPreference = 'Stop'
docker build -f .\49eb66d2debb.Dockerfile -t agentaudit-validation-49eb66d2debb .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-49eb66d2debb