$ErrorActionPreference = 'Stop'
docker build -f .\a0652f481e81.Dockerfile -t agentaudit-validation-a0652f481e81 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-a0652f481e81