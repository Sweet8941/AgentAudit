$ErrorActionPreference = 'Stop'
docker build -f .\04aa4316574a.Dockerfile -t agentaudit-validation-04aa4316574a .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-04aa4316574a