$ErrorActionPreference = 'Stop'
docker build -f .\22ede81da1e9.Dockerfile -t agentaudit-validation-22ede81da1e9 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-22ede81da1e9