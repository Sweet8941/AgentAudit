$ErrorActionPreference = 'Stop'
docker build -f .\53a42a793c32.Dockerfile -t agentaudit-validation-53a42a793c32 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-53a42a793c32