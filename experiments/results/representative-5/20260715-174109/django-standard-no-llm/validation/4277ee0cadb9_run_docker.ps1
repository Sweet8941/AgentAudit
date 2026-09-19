$ErrorActionPreference = 'Stop'
docker build -f .\4277ee0cadb9.Dockerfile -t agentaudit-validation-4277ee0cadb9 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-4277ee0cadb9