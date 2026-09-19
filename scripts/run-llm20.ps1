param(
    [string]$RunId = (Get-Date -Format "yyyyMMdd-HHmmss"),
    [int]$Limit = 20,
    [double]$SoftBudgetCny = 40.0,
    [double]$HardBudgetCny = 40.0,
    [switch]$ConfirmPaidRun
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

if (-not $ConfirmPaidRun) {
    throw "This command makes paid LLM calls. Re-run with -ConfirmPaidRun after checking the manifest, providers, and campaign budget."
}
if ($SoftBudgetCny -gt $HardBudgetCny) {
    throw "SoftBudgetCny cannot exceed HardBudgetCny."
}
if ($Limit -lt 1 -or $Limit -gt 20) {
    throw "Limit must be between 1 and 20."
}

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$Manifest = Join-Path $RepoRoot "targets\evaluation-historical-20.json"
$OutputDir = Join-Path $RepoRoot "experiments\results\llm-20\$RunId"
$Ledger = Join-Path $OutputDir "llm-campaign-usage.jsonl"
$AgentAudit = Join-Path $RepoRoot ".venv\Scripts\agentaudit.exe"

if (-not (Test-Path -LiteralPath $AgentAudit)) {
    throw "AgentAudit executable not found: $AgentAudit"
}
if (-not (Test-Path -LiteralPath $Manifest)) {
    throw "Manifest not found: $Manifest"
}
if (Test-Path -LiteralPath $OutputDir) {
    throw "Output directory already exists; use a new RunId so evidence is not overwritten: $OutputDir"
}

. (Join-Path $RepoRoot "scripts\activate-tools.ps1")

$Arguments = @(
    "batch", $Manifest,
    "--out", $OutputDir,
    "--mode", "research",
    "--scanner", "rules",
    "--scanner", "semgrep",
    "--scanner", "gitleaks",
    "--review",
    "--validate",
    "--llm",
    "--llm-profile", "xfyun",
    "--llm-rounds", "1",
    "--llm-top-n", "3",
    "--budget-iterations", "3",
    "--budget-total", "15",
    "--search", "mcts",
    "--budget-soft", $SoftBudgetCny.ToString([Globalization.CultureInfo]::InvariantCulture),
    "--budget-hard", $HardBudgetCny.ToString([Globalization.CultureInfo]::InvariantCulture),
    "--budget-ledger", $Ledger,
    "--limit", $Limit.ToString()
)

Write-Host "Starting LLM-$Limit experiment" -ForegroundColor Cyan
Write-Host "Manifest: $Manifest"
Write-Host "Output:   $OutputDir"
Write-Host "Budget:   CNY $SoftBudgetCny soft / CNY $HardBudgetCny hard for the whole campaign"

& $AgentAudit @Arguments
if ($LASTEXITCODE -ne 0) {
    throw "LLM experiment failed with exit code $LASTEXITCODE. Keep the output directory for diagnosis; do not overwrite it."
}

$BatchJson = Join-Path $OutputDir "batch-report.json"
if (-not (Test-Path -LiteralPath $BatchJson)) {
    throw "Batch report was not generated: $BatchJson"
}
$Summary = Get-Content -Raw -Encoding UTF8 -LiteralPath $BatchJson | ConvertFrom-Json
Write-Host "Completed: $($Summary.scanned_targets)/$($Summary.total_targets); failed=$($Summary.failed_targets)" -ForegroundColor Green
Write-Host "LLM calls=$($Summary.llm_budget.total_calls); cost CNY=$($Summary.llm_budget.total_cost_cny)"
Write-Host "Open the FastAPI console and select 实验报告, or open: $OutputDir\batch-report.html"
