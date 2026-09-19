param(
    [string]$RunId = (Get-Date -Format "yyyyMMdd-HHmmss"),
    [int]$Limit = 10,
    [double]$SoftBudgetCny = 16.0,
    [double]$HardBudgetCny = 20.0,
    [switch]$PreflightOnly,
    [switch]$ConfirmPaidRun
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

if ($SoftBudgetCny -gt $HardBudgetCny) {
    throw "SoftBudgetCny cannot exceed HardBudgetCny."
}
if ($HardBudgetCny -gt 40.0) {
    throw "HardBudgetCny must not exceed the previously approved CNY 40 campaign ceiling."
}
if ($Limit -lt 1 -or $Limit -gt 10) {
    throw "Limit must be between 1 and 10."
}

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Manifest = Join-Path $RepoRoot "targets\evaluation-deep-5-pairs.json"
$Resolved = Join-Path $RepoRoot "datasets\ground-truth\resolved-versions.json"
$AgentAudit = Join-Path $RepoRoot ".venv\Scripts\agentaudit.exe"
$OutputDir = Join-Path $RepoRoot "experiments\results\deep-5\$RunId"
$Ledger = Join-Path $OutputDir "llm-campaign-usage.jsonl"

foreach ($required in @($Manifest, $Resolved, $AgentAudit)) {
    if (-not (Test-Path -LiteralPath $required)) {
        throw "Required input is missing: $required"
    }
}
if (Test-Path -LiteralPath $OutputDir) {
    throw "Output directory already exists. Use a new RunId: $OutputDir"
}

. (Join-Path $RepoRoot "scripts\activate-tools.ps1")

$versionData = Get-Content -Raw -Encoding UTF8 -LiteralPath $Resolved | ConvertFrom-Json
if ($versionData.targets.Count -ne 10) {
    throw "Expected 10 resolved targets, got $($versionData.targets.Count)."
}
foreach ($target in $versionData.targets) {
    if (-not $target.clean -or -not (Test-Path -LiteralPath $target.local_path)) {
        throw "Unusable ground-truth checkout: $($target.name)"
    }
}

& (Join-Path $RepoRoot "scripts\verify-deep5-harnesses.ps1") -RunId "$RunId-preflight"
if ($LASTEXITCODE -ne 0) {
    throw "Deep-5 Docker harness preflight failed."
}

& $AgentAudit llm-check --profile xfyun --no-request
if ($LASTEXITCODE -ne 0) { throw "Auditor profile is not configured." }
& $AgentAudit llm-check --profile deepseek --no-request
if ($LASTEXITCODE -ne 0) { throw "DeepSeek profile is not configured." }

if ($PreflightOnly) {
    Write-Host "Preflight complete. No paid LLM request was sent." -ForegroundColor Green
    exit 0
}
if (-not $ConfirmPaidRun) {
    throw "This stage makes paid LLM calls. Re-run with -ConfirmPaidRun after reviewing the preflight evidence."
}

$arguments = @(
    "batch", $Manifest,
    "--out", $OutputDir,
    "--mode", "research",
    "--scanner", "rules",
    "--scanner", "semgrep",
    "--scanner", "gitleaks",
    "--scanner", "bandit",
    "--scanner", "osv",
    "--scanner", "pip-audit",
    "--scanner", "npm-audit",
    "--scanner", "gosec",
    "--scanner", "codeql",
    "--scanner", "joern",
    "--review",
    "--validate",
    "--llm",
    "--llm-rounds", "3",
    "--llm-top-n", "5",
    "--budget-iterations", "5",
    "--budget-total", "30",
    "--search", "mcts",
    "--budget-soft", $SoftBudgetCny.ToString([Globalization.CultureInfo]::InvariantCulture),
    "--budget-hard", $HardBudgetCny.ToString([Globalization.CultureInfo]::InvariantCulture),
    "--budget-ledger", $Ledger,
    "--limit", $Limit.ToString()
)

Write-Host "Starting Deep-5 official source-pair scan" -ForegroundColor Cyan
Write-Host "Targets: $Limit/10; role routing: Auditor=xfyun profile, Critic/Judge=DeepSeek official API"
Write-Host "Budget: CNY $SoftBudgetCny soft / CNY $HardBudgetCny hard for the whole campaign"
Write-Host "CodeQL: full target. Joern: full target when <= AGENTAUDIT_JOERN_MAX_SOURCE_FILES; otherwise explicit skipped status."

& $AgentAudit @arguments
if ($LASTEXITCODE -ne 0) {
    throw "Deep-5 scan failed with exit code $LASTEXITCODE. Evidence was retained at $OutputDir."
}

$batchPath = Join-Path $OutputDir "batch-report.json"
$summary = Get-Content -Raw -Encoding UTF8 -LiteralPath $batchPath | ConvertFrom-Json
Write-Host "Completed: $($summary.scanned_targets)/$($summary.total_targets); failed=$($summary.failed_targets)" -ForegroundColor Green
Write-Host "LLM calls=$($summary.llm_budget.total_calls); cost CNY=$($summary.llm_budget.total_cost_cny)"
Write-Host "Report: $OutputDir\batch-report.html"
