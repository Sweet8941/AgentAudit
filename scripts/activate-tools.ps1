$ProjectRoot = Split-Path -Parent $PSScriptRoot
$RuntimeRoot = Split-Path -Parent (Split-Path -Parent $ProjectRoot)
$JdkRoot = Join-Path $RuntimeRoot "tools-runtime\jdk21\jdk-21.0.7+6"
$JdkBin = Join-Path $JdkRoot "bin"
$GoBin = Join-Path $RuntimeRoot "tools-runtime\go\go\bin"
$PhpBin = Join-Path $RuntimeRoot "tools-runtime\php"
$GradleBin = Join-Path $RuntimeRoot "tools-runtime\gradle\gradle-8.14\bin"
$CmakeBin = Join-Path $RuntimeRoot "tools-runtime\cmake\cmake-3.31.6-windows-x86_64\bin"
$ComposerBin = Join-Path $RuntimeRoot "tools-runtime\composer"
$VenvScripts = Join-Path $ProjectRoot ".venv\Scripts"
$GitleaksBin = Join-Path $ProjectRoot "tools\gitleaks"
$OsvBin = Join-Path $ProjectRoot "tools\osv-scanner"
$CodeqlBin = Join-Path $ProjectRoot "tools\codeql"
$JoernBin = Join-Path $ProjectRoot "tools\joern"
$JoernNestedBin = Join-Path $ProjectRoot "tools\joern\bin"
$JoernCliBin = Join-Path $ProjectRoot "tools\joern-cli"
$JoernCliNestedBin = Join-Path $ProjectRoot "tools\joern-cli\bin"
$DockerBin = "C:\Users\yayag\AppData\Local\Programs\DockerDesktop\resources\bin"
$SemgrepDir = Join-Path $ProjectRoot ".semgrep"

New-Item -ItemType Directory -Force -Path $SemgrepDir | Out-Null
$env:SEMGREP_LOG_FILE = Join-Path $SemgrepDir "semgrep.log"

if (Test-Path $JdkBin) {
    $env:JAVA_HOME = $JdkRoot
}

$paths = @($JdkBin, $GoBin, $PhpBin, $GradleBin, $CmakeBin, $ComposerBin, $VenvScripts, $GitleaksBin, $OsvBin, $CodeqlBin, $JoernBin, $JoernNestedBin, $JoernCliBin, $JoernCliNestedBin, $DockerBin)
foreach ($path in $paths) {
    if ((Test-Path $path) -and ($env:Path -notlike "*$path*")) {
        $env:Path = "$path;$env:Path"
    }
}

Write-Host "AgentAudit-LookSec tools activated for this PowerShell session."
Write-Host "Project: $ProjectRoot"
Write-Host "Java:    $env:JAVA_HOME"
Write-Host "Python:  $VenvScripts"
Write-Host "Tools:   $GitleaksBin ; $OsvBin ; $CodeqlBin ; $JoernBin ; $JoernCliBin"
Write-Host "Docker:  $DockerBin"
