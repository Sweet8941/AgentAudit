$ErrorActionPreference = 'Stop'
docker build -f .\ebd2c051bf8c.Dockerfile -t agentaudit-validation-ebd2c051bf8c .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ebd2c051bf8c