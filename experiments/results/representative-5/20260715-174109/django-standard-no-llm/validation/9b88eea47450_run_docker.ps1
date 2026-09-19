$ErrorActionPreference = 'Stop'
docker build -f .\9b88eea47450.Dockerfile -t agentaudit-validation-9b88eea47450 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9b88eea47450