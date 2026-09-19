$ErrorActionPreference = 'Stop'
docker build -f .\9da1c2a91efd.Dockerfile -t agentaudit-validation-9da1c2a91efd .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-9da1c2a91efd