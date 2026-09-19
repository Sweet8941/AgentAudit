$ErrorActionPreference = 'Stop'
docker build -f .\2120e30f1d48.Dockerfile -t agentaudit-validation-2120e30f1d48 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-2120e30f1d48