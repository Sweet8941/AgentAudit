$ErrorActionPreference = 'Stop'
docker build -f .\201b61067e0b.Dockerfile -t agentaudit-validation-201b61067e0b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-201b61067e0b