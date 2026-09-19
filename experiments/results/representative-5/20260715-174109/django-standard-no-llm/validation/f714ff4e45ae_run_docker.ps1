$ErrorActionPreference = 'Stop'
docker build -f .\f714ff4e45ae.Dockerfile -t agentaudit-validation-f714ff4e45ae .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f714ff4e45ae