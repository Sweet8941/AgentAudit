$ErrorActionPreference = 'Stop'
docker build -f .\847dc5970a2d.Dockerfile -t agentaudit-validation-847dc5970a2d .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-847dc5970a2d