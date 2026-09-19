$ErrorActionPreference = 'Stop'
docker build -f .\b1276cc57af8.Dockerfile -t agentaudit-validation-b1276cc57af8 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-b1276cc57af8