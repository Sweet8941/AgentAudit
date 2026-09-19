$ErrorActionPreference = 'Stop'
docker build -f .\740a5729f7ae.Dockerfile -t agentaudit-validation-740a5729f7ae .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-740a5729f7ae