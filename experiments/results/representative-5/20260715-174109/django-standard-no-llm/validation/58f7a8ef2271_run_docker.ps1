$ErrorActionPreference = 'Stop'
docker build -f .\58f7a8ef2271.Dockerfile -t agentaudit-validation-58f7a8ef2271 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-58f7a8ef2271