$ErrorActionPreference = 'Stop'
docker build -f .\7c5d47afa037.Dockerfile -t agentaudit-validation-7c5d47afa037 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-7c5d47afa037