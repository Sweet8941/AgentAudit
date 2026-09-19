$ErrorActionPreference = 'Stop'
docker build -f .\4467edabdf2e.Dockerfile -t agentaudit-validation-4467edabdf2e .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4467edabdf2e