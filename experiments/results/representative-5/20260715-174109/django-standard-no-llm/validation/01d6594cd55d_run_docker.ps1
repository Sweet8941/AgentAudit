$ErrorActionPreference = 'Stop'
docker build -f .\01d6594cd55d.Dockerfile -t agentaudit-validation-01d6594cd55d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-01d6594cd55d