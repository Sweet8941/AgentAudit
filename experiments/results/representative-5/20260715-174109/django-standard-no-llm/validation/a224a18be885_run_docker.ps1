$ErrorActionPreference = 'Stop'
docker build -f .\a224a18be885.Dockerfile -t agentaudit-validation-a224a18be885 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-a224a18be885