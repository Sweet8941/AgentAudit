$ErrorActionPreference = 'Stop'
docker build -f .\9bf65e81ffb8.Dockerfile -t agentaudit-validation-9bf65e81ffb8 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9bf65e81ffb8