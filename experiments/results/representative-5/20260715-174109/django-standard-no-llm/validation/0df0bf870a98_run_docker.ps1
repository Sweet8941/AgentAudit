$ErrorActionPreference = 'Stop'
docker build -f .\0df0bf870a98.Dockerfile -t agentaudit-validation-0df0bf870a98 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0df0bf870a98