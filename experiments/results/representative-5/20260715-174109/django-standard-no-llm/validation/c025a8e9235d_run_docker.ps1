$ErrorActionPreference = 'Stop'
docker build -f .\c025a8e9235d.Dockerfile -t agentaudit-validation-c025a8e9235d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-c025a8e9235d