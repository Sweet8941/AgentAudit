$ErrorActionPreference = 'Stop'
docker build -f .\89ee44ea937e.Dockerfile -t agentaudit-validation-89ee44ea937e .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-89ee44ea937e