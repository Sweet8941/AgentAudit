$ErrorActionPreference = 'Stop'
docker build -f .\23aeb86f8aa8.Dockerfile -t agentaudit-validation-23aeb86f8aa8 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-23aeb86f8aa8