$ErrorActionPreference = 'Stop'
docker build -f .\1d32e817d22b.Dockerfile -t agentaudit-validation-1d32e817d22b .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-1d32e817d22b