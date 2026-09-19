$ErrorActionPreference = 'Stop'
docker build -f .\bdd3b8b92039.Dockerfile -t agentaudit-validation-bdd3b8b92039 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-bdd3b8b92039