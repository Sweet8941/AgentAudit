$ErrorActionPreference = 'Stop'
docker build -f .\0253602e750e.Dockerfile -t agentaudit-validation-0253602e750e .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-0253602e750e