$ErrorActionPreference = 'Stop'
docker build -f .\0059f02f91f2.Dockerfile -t agentaudit-validation-0059f02f91f2 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0059f02f91f2