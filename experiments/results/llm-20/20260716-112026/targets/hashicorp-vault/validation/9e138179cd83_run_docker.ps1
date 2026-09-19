$ErrorActionPreference = 'Stop'
docker build -f .\9e138179cd83.Dockerfile -t agentaudit-validation-9e138179cd83 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9e138179cd83