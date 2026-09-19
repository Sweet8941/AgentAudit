$ErrorActionPreference = 'Stop'
docker build -f .\877d4dcc8be3.Dockerfile -t agentaudit-validation-877d4dcc8be3 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-877d4dcc8be3