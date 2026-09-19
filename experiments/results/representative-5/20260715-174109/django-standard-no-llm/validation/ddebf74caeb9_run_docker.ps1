$ErrorActionPreference = 'Stop'
docker build -f .\ddebf74caeb9.Dockerfile -t agentaudit-validation-ddebf74caeb9 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ddebf74caeb9