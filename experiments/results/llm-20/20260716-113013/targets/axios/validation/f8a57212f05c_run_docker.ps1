$ErrorActionPreference = 'Stop'
docker build -f .\f8a57212f05c.Dockerfile -t agentaudit-validation-f8a57212f05c .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-f8a57212f05c