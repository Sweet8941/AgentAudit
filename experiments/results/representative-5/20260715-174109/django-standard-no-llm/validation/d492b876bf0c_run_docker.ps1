$ErrorActionPreference = 'Stop'
docker build -f .\d492b876bf0c.Dockerfile -t agentaudit-validation-d492b876bf0c .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-d492b876bf0c