$ErrorActionPreference = 'Stop'
docker build -f .\657a148159f9.Dockerfile -t agentaudit-validation-657a148159f9 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-657a148159f9