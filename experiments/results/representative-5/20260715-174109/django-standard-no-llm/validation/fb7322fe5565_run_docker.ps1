$ErrorActionPreference = 'Stop'
docker build -f .\fb7322fe5565.Dockerfile -t agentaudit-validation-fb7322fe5565 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-fb7322fe5565