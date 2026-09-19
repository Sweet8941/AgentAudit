$ErrorActionPreference = 'Stop'
docker build -f .\058e922a21e6.Dockerfile -t agentaudit-validation-058e922a21e6 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-058e922a21e6