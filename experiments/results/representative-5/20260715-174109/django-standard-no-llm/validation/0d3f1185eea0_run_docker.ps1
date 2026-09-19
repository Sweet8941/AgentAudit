$ErrorActionPreference = 'Stop'
docker build -f .\0d3f1185eea0.Dockerfile -t agentaudit-validation-0d3f1185eea0 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0d3f1185eea0