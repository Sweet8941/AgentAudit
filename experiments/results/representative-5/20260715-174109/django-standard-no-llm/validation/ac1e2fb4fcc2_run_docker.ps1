$ErrorActionPreference = 'Stop'
docker build -f .\ac1e2fb4fcc2.Dockerfile -t agentaudit-validation-ac1e2fb4fcc2 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ac1e2fb4fcc2