$ErrorActionPreference = 'Stop'
docker build -f .\e81e8d13d9d6.Dockerfile -t agentaudit-validation-e81e8d13d9d6 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-e81e8d13d9d6