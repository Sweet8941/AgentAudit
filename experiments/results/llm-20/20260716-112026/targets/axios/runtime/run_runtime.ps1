$ErrorActionPreference = "Stop"
$docker = "C:\Users\yayag\AppData\Local\Programs\DockerDesktop\resources\bin\docker.EXE"
$image = "agentaudit-target"
& $docker build -f "$PSScriptRoot\Dockerfile.agentaudit" -t $image "E:\Code\semester6\AgentAudit\test\axios-1.x"
& $docker run --rm -p 3000:3000 --name agentaudit-target-runtime $image
