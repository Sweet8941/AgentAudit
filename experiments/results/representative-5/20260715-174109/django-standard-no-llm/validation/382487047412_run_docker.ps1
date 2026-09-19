$ErrorActionPreference = 'Stop'
docker build -f .\382487047412.Dockerfile -t agentaudit-validation-382487047412 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-382487047412