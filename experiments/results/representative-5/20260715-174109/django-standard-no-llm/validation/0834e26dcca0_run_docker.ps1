$ErrorActionPreference = 'Stop'
docker build -f .\0834e26dcca0.Dockerfile -t agentaudit-validation-0834e26dcca0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0834e26dcca0