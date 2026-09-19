$ErrorActionPreference = 'Stop'
docker build -f .\4b43b1d4145a.Dockerfile -t agentaudit-validation-4b43b1d4145a .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4b43b1d4145a