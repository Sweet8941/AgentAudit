$ErrorActionPreference = 'Stop'
docker build -f .\9466c3ecb65b.Dockerfile -t agentaudit-validation-9466c3ecb65b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9466c3ecb65b