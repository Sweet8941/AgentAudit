$ErrorActionPreference = 'Stop'
docker build -f .\91b8a11aaf16.Dockerfile -t agentaudit-validation-91b8a11aaf16 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-91b8a11aaf16