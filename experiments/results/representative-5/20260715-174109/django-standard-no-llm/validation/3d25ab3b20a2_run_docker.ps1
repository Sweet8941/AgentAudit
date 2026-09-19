$ErrorActionPreference = 'Stop'
docker build -f .\3d25ab3b20a2.Dockerfile -t agentaudit-validation-3d25ab3b20a2 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-3d25ab3b20a2