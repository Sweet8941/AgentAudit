$ErrorActionPreference = 'Stop'
docker build -f .\55738905ceaa.Dockerfile -t agentaudit-validation-55738905ceaa .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-55738905ceaa