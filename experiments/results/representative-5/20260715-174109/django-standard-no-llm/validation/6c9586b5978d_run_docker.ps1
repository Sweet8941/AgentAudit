$ErrorActionPreference = 'Stop'
docker build -f .\6c9586b5978d.Dockerfile -t agentaudit-validation-6c9586b5978d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-6c9586b5978d