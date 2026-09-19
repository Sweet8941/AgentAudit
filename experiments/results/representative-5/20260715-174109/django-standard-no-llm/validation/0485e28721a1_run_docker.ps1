$ErrorActionPreference = 'Stop'
docker build -f .\0485e28721a1.Dockerfile -t agentaudit-validation-0485e28721a1 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0485e28721a1