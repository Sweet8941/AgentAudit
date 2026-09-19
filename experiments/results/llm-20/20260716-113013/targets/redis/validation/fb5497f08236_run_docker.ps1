$ErrorActionPreference = 'Stop'
docker build -f .\fb5497f08236.Dockerfile -t agentaudit-validation-fb5497f08236 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-fb5497f08236