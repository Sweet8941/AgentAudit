$ErrorActionPreference = 'Stop'
docker build -f .\284852aba70a.Dockerfile -t agentaudit-validation-284852aba70a .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-284852aba70a