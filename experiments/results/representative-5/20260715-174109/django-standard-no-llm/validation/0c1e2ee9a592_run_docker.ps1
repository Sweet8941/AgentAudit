$ErrorActionPreference = 'Stop'
docker build -f .\0c1e2ee9a592.Dockerfile -t agentaudit-validation-0c1e2ee9a592 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0c1e2ee9a592