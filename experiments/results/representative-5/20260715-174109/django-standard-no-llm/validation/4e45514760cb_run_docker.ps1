$ErrorActionPreference = 'Stop'
docker build -f .\4e45514760cb.Dockerfile -t agentaudit-validation-4e45514760cb .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4e45514760cb