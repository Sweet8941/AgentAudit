$ErrorActionPreference = 'Stop'
docker build -f .\f60afaf0f097.Dockerfile -t agentaudit-validation-f60afaf0f097 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f60afaf0f097