$ErrorActionPreference = 'Stop'
docker build -f .\60db4785912a.Dockerfile -t agentaudit-validation-60db4785912a .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-60db4785912a