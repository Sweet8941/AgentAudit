$ErrorActionPreference = 'Stop'
docker build -f .\fdb5de2a356c.Dockerfile -t agentaudit-validation-fdb5de2a356c .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-fdb5de2a356c