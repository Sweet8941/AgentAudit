$ErrorActionPreference = 'Stop'
docker build -f .\3523bf91b521.Dockerfile -t agentaudit-validation-3523bf91b521 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-3523bf91b521