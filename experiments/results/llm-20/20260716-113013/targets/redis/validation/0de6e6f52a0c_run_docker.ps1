$ErrorActionPreference = 'Stop'
docker build -f .\0de6e6f52a0c.Dockerfile -t agentaudit-validation-0de6e6f52a0c .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0de6e6f52a0c