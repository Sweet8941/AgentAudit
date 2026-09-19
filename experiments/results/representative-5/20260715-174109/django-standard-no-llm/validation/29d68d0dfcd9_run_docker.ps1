$ErrorActionPreference = 'Stop'
docker build -f .\29d68d0dfcd9.Dockerfile -t agentaudit-validation-29d68d0dfcd9 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-29d68d0dfcd9