$ErrorActionPreference = 'Stop'
docker build -f .\c85c63c14192.Dockerfile -t agentaudit-validation-c85c63c14192 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-c85c63c14192