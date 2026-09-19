$ErrorActionPreference = 'Stop'
docker build -f .\b73fe0ff2626.Dockerfile -t agentaudit-validation-b73fe0ff2626 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-b73fe0ff2626