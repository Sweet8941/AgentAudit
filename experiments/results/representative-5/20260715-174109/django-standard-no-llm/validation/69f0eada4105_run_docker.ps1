$ErrorActionPreference = 'Stop'
docker build -f .\69f0eada4105.Dockerfile -t agentaudit-validation-69f0eada4105 .
docker run --rm --network none --read-only --cap-drop ALL agentaudit-validation-69f0eada4105