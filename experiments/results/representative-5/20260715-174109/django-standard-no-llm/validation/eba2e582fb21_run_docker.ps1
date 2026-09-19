$ErrorActionPreference = 'Stop'
docker build -f .\eba2e582fb21.Dockerfile -t agentaudit-validation-eba2e582fb21 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-eba2e582fb21