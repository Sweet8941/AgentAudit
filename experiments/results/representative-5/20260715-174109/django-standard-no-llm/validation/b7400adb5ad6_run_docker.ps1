$ErrorActionPreference = 'Stop'
docker build -f .\b7400adb5ad6.Dockerfile -t agentaudit-validation-b7400adb5ad6 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-b7400adb5ad6