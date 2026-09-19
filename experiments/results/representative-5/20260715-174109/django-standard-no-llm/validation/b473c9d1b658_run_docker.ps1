$ErrorActionPreference = 'Stop'
docker build -f .\b473c9d1b658.Dockerfile -t agentaudit-validation-b473c9d1b658 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-b473c9d1b658