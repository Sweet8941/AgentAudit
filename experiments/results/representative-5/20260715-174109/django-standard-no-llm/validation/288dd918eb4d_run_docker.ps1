$ErrorActionPreference = 'Stop'
docker build -f .\288dd918eb4d.Dockerfile -t agentaudit-validation-288dd918eb4d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-288dd918eb4d