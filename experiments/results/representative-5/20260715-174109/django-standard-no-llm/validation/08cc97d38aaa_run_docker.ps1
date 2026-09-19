$ErrorActionPreference = 'Stop'
docker build -f .\08cc97d38aaa.Dockerfile -t agentaudit-validation-08cc97d38aaa .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-08cc97d38aaa