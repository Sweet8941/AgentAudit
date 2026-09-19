$ErrorActionPreference = 'Stop'
docker build -f .\4c15af59548b.Dockerfile -t agentaudit-validation-4c15af59548b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4c15af59548b