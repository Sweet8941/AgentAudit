$ErrorActionPreference = 'Stop'
docker build -f .\b65081294252.Dockerfile -t agentaudit-validation-b65081294252 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-b65081294252