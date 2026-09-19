$ErrorActionPreference = "Stop"
$docker = "C:\Users\yayag\AppData\Local\Programs\DockerDesktop\resources\bin\docker.EXE"
$image = "agentaudit-target"
& $docker build -f "$PSScriptRoot\Dockerfile.agentaudit" -t $image "E:\Code\semester6\AgentAudit\test\framework-13.x"
& $docker run --rm -p 11211:11211 --name agentaudit-target-runtime $image
