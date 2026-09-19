$ErrorActionPreference = 'Stop'
docker build -f .\08f9c1b0fd22.Dockerfile -t agentaudit-validation-08f9c1b0fd22 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-08f9c1b0fd22