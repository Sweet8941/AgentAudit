$ErrorActionPreference = 'Stop'
docker build -f .\c1382581a413.Dockerfile -t agentaudit-validation-c1382581a413 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-c1382581a413