$ErrorActionPreference = 'Stop'
docker build -f .\70090e808cea.Dockerfile -t agentaudit-validation-70090e808cea .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-70090e808cea