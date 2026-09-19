$ErrorActionPreference = 'Stop'
docker build -f .\d9115dd170ab.Dockerfile -t agentaudit-validation-d9115dd170ab .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-d9115dd170ab