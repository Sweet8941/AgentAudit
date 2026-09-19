$ErrorActionPreference = 'Stop'
docker build -f .\29e51e16d76e.Dockerfile -t agentaudit-validation-29e51e16d76e .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-29e51e16d76e