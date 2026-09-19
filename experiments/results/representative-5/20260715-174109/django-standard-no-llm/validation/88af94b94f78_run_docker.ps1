$ErrorActionPreference = 'Stop'
docker build -f .\88af94b94f78.Dockerfile -t agentaudit-validation-88af94b94f78 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-88af94b94f78