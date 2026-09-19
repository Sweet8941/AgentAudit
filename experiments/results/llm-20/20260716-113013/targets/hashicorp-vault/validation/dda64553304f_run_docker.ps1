$ErrorActionPreference = 'Stop'
docker build -f .\dda64553304f.Dockerfile -t agentaudit-validation-dda64553304f .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-dda64553304f