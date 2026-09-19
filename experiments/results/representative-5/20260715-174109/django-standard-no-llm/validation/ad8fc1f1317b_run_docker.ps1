$ErrorActionPreference = 'Stop'
docker build -f .\ad8fc1f1317b.Dockerfile -t agentaudit-validation-ad8fc1f1317b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ad8fc1f1317b