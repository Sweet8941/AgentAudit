$ErrorActionPreference = 'Stop'
docker build -f .\70a17ff5d2a0.Dockerfile -t agentaudit-validation-70a17ff5d2a0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-70a17ff5d2a0