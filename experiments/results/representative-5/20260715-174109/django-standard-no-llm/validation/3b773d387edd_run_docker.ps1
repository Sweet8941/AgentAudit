$ErrorActionPreference = 'Stop'
docker build -f .\3b773d387edd.Dockerfile -t agentaudit-validation-3b773d387edd .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-3b773d387edd