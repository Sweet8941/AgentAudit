$ErrorActionPreference = "Stop"
$docker = "C:\Users\yayag\AppData\Local\Programs\DockerDesktop\resources\bin\docker.EXE"
$image = "agentaudit-target"
& $docker build -f "$PSScriptRoot\Dockerfile.agentaudit" -t $image "E:\Code\semester6\AgentAudit\test\wordpress-develop-trunk"
& $docker run --rm -p 8889:8889 --name agentaudit-target-runtime $image
