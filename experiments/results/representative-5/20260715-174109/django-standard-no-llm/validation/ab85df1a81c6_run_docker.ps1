$ErrorActionPreference = 'Stop'
docker build -f .\ab85df1a81c6.Dockerfile -t agentaudit-validation-ab85df1a81c6 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-ab85df1a81c6