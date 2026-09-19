$ErrorActionPreference = 'Stop'
docker build -f .\5fc051bf50e8.Dockerfile -t agentaudit-validation-5fc051bf50e8 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-5fc051bf50e8