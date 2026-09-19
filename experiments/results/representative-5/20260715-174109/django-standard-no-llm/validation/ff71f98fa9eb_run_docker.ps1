$ErrorActionPreference = 'Stop'
docker build -f .\ff71f98fa9eb.Dockerfile -t agentaudit-validation-ff71f98fa9eb .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ff71f98fa9eb