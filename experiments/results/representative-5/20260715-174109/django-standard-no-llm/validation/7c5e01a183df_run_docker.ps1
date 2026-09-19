$ErrorActionPreference = 'Stop'
docker build -f .\7c5e01a183df.Dockerfile -t agentaudit-validation-7c5e01a183df .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-7c5e01a183df