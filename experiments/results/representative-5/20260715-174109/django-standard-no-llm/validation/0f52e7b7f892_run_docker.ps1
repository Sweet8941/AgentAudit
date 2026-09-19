$ErrorActionPreference = 'Stop'
docker build -f .\0f52e7b7f892.Dockerfile -t agentaudit-validation-0f52e7b7f892 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0f52e7b7f892