$ErrorActionPreference = 'Stop'
docker build -f .\4887b9cbdcae.Dockerfile -t agentaudit-validation-4887b9cbdcae .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4887b9cbdcae