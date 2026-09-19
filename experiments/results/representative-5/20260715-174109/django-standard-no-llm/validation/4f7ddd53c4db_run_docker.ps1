$ErrorActionPreference = 'Stop'
docker build -f .\4f7ddd53c4db.Dockerfile -t agentaudit-validation-4f7ddd53c4db .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4f7ddd53c4db