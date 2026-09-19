$ErrorActionPreference = 'Stop'
docker build -f .\29bbd854eb39.Dockerfile -t agentaudit-validation-29bbd854eb39 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-29bbd854eb39