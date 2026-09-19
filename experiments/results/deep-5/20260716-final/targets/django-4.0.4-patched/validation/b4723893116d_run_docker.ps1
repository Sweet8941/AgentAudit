$ErrorActionPreference = 'Stop'
docker build -f .\b4723893116d.Dockerfile -t agentaudit-validation-b4723893116d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-b4723893116d