$ErrorActionPreference = 'Stop'
docker build -f .\76b30beab4ac.Dockerfile -t agentaudit-validation-76b30beab4ac .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-76b30beab4ac