$ErrorActionPreference = 'Stop'
docker build -f .\95b60b141035.Dockerfile -t agentaudit-validation-95b60b141035 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-95b60b141035