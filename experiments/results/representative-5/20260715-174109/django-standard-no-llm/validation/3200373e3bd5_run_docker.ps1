$ErrorActionPreference = 'Stop'
docker build -f .\3200373e3bd5.Dockerfile -t agentaudit-validation-3200373e3bd5 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-3200373e3bd5