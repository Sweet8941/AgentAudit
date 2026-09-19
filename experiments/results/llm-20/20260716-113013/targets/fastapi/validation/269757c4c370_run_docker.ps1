$ErrorActionPreference = 'Stop'
docker build -f .\269757c4c370.Dockerfile -t agentaudit-validation-269757c4c370 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-269757c4c370