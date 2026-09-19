$ErrorActionPreference = 'Stop'
docker build -f .\d551f33738c0.Dockerfile -t agentaudit-validation-d551f33738c0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-d551f33738c0