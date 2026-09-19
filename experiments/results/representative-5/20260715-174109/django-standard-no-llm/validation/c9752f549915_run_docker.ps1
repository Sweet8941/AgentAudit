$ErrorActionPreference = 'Stop'
docker build -f .\c9752f549915.Dockerfile -t agentaudit-validation-c9752f549915 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-c9752f549915