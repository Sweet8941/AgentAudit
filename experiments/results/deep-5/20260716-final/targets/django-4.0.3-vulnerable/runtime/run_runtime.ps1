$ErrorActionPreference = "Stop"
$docker = "C:\Users\yayag\AppData\Local\Programs\DockerDesktop\resources\bin\docker.EXE"
$image = "agentaudit-target"
& $docker build -f "$PSScriptRoot\Dockerfile.agentaudit" -t $image "E:\Code\semester6\AgentAudit\1\AgentAudit\datasets\ground-truth\checkouts\django-vulnerable"
& $docker run --rm -p 8000:8000 --name agentaudit-target-runtime $image
