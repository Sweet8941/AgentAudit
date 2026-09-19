$ErrorActionPreference = 'Stop'
docker build -f .\58b8276fdadb.Dockerfile -t agentaudit-validation-58b8276fdadb .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-58b8276fdadb