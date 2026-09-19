$ErrorActionPreference = 'Stop'
docker build -f .\83ef48e807a6.Dockerfile -t agentaudit-validation-83ef48e807a6 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-83ef48e807a6