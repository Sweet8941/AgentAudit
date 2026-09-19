$ErrorActionPreference = 'Stop'
docker build -f .\4d8ee7141b5d.Dockerfile -t agentaudit-validation-4d8ee7141b5d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4d8ee7141b5d