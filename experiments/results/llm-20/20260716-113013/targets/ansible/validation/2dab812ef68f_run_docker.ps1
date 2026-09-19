$ErrorActionPreference = 'Stop'
docker build -f .\2dab812ef68f.Dockerfile -t agentaudit-validation-2dab812ef68f .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-2dab812ef68f