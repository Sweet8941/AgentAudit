$ErrorActionPreference = 'Stop'
docker build -f .\ad7ea2738a80.Dockerfile -t agentaudit-validation-ad7ea2738a80 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ad7ea2738a80