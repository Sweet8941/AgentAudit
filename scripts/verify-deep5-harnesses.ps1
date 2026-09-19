param(
    [string]$RunId = (Get-Date -Format "yyyyMMdd-HHmmss")
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$ResolvedPath = Join-Path $RepoRoot "datasets\ground-truth\resolved-versions.json"
$HarnessRoot = Join-Path $RepoRoot "tests\ground_truth_harnesses"
$OutputRoot = Join-Path $RepoRoot "reports\deep5-harness\$RunId"

if (-not (Test-Path -LiteralPath $ResolvedPath)) {
    throw "Resolved version evidence is missing. Run scripts\prepare-deep5-pairs.ps1 first."
}
if (-not (Get-Command docker -ErrorAction SilentlyContinue)) {
    throw "Docker CLI is unavailable."
}

$resolved = Get-Content -Raw -Encoding UTF8 -LiteralPath $ResolvedPath | ConvertFrom-Json
$groups = $resolved.targets | Group-Object pair_id
New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null
$results = @()

foreach ($group in $groups) {
    $vulnerable = $group.Group | Where-Object version_role -eq "vulnerable" | Select-Object -First 1
    $patched = $group.Group | Where-Object version_role -eq "patched" | Select-Object -First 1
    if (-not $vulnerable -or -not $patched) {
        throw "Incomplete pair: $($group.Name)"
    }

    $containerName = "agentaudit-deep5-$($group.Name -replace '[^a-zA-Z0-9_.-]', '-')"
    $arguments = @(
        "run", "--rm",
        "--name", $containerName,
        "--network", "none",
        "--read-only",
        "--cap-drop", "ALL",
        "--security-opt", "no-new-privileges",
        "--mount", "type=bind,src=$($vulnerable.local_path),dst=/vulnerable,readonly",
        "--mount", "type=bind,src=$($patched.local_path),dst=/patched,readonly",
        "--mount", "type=bind,src=$HarnessRoot,dst=/harness,readonly",
        "python:3.12-slim",
        "python", "/harness/verify_pairs.py",
        "--manifest", "/harness/pairs.json",
        "--pair", $group.Name,
        "--vulnerable-root", "/vulnerable",
        "--patched-root", "/patched"
    )

    Write-Host "Verifying $($group.Name) in isolated Docker..." -ForegroundColor Cyan
    $started = Get-Date
    $output = & docker @arguments 2>&1
    $exitCode = $LASTEXITCODE
    $logPath = Join-Path $OutputRoot "$($group.Name)-docker.log"
    $output | Set-Content -Encoding UTF8 -LiteralPath $logPath
    $remaining = @(docker ps -a --filter "name=^/$containerName$" --format "{{.Names}}")
    $cleanupOk = $remaining.Count -eq 0

    $results += [ordered]@{
        pair_id = $group.Name
        status = if ($exitCode -eq 0 -and $cleanupOk) { "passed" } else { "failed" }
        oracle = "containerized-patch-boundary"
        docker_image = "python:3.12-slim"
        network = "none"
        read_only = $true
        cap_drop = "ALL"
        exit_code = $exitCode
        cleanup_success = $cleanupOk
        elapsed_seconds = [math]::Round(((Get-Date) - $started).TotalSeconds, 3)
        log = $logPath
        limitation = "Patch-boundary evidence only; not a network exploit confirmation."
    }
    if ($exitCode -ne 0 -or -not $cleanupOk) {
        throw "Docker pair oracle failed for $($group.Name). See $logPath"
    }
}

$failedResults = @($results | Where-Object status -ne "passed")
$passedResults = @($results | Where-Object status -eq "passed")
$summary = [ordered]@{
    generated_at = (Get-Date).ToUniversalTime().ToString("o")
    status = if ($failedResults.Count -eq 0) { "passed" } else { "failed" }
    pair_count = $results.Count
    passed = $passedResults.Count
    results = $results
}
$summary | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 -LiteralPath (Join-Path $OutputRoot "harness-summary.json")
Write-Host "Deep-5 Docker patch oracles passed: $($summary.passed)/$($summary.pair_count)" -ForegroundColor Green
Write-Host "Evidence: $OutputRoot"
