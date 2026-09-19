$ErrorActionPreference = 'Stop'
docker build -f .\faba0128ba90.Dockerfile -t agentaudit-validation-faba0128ba90 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-faba0128ba90