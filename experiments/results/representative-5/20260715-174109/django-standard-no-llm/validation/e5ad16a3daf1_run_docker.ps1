$ErrorActionPreference = 'Stop'
docker build -f .\e5ad16a3daf1.Dockerfile -t agentaudit-validation-e5ad16a3daf1 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-e5ad16a3daf1