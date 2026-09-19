$ErrorActionPreference = 'Stop'
docker build -f .\7502142cb362.Dockerfile -t agentaudit-validation-7502142cb362 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-7502142cb362