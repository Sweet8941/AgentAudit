$ErrorActionPreference = 'Stop'
docker build -f .\e0fe408bccfe.Dockerfile -t agentaudit-validation-e0fe408bccfe .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-e0fe408bccfe