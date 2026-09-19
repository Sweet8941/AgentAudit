# AgentAudit-LookSec 实验运行脚本集
# 在 Windows PowerShell 中执行，需先激活工具环境

$ErrorActionPreference = "Stop"
$ProjectRoot = "E:\Code\semester6\AgentAudit\1\AgentAudit"
$TestRoot = "E:\Code\semester6\AgentAudit\test"
$ResultsRoot = "$ProjectRoot\experiments\results"

function Invoke-AgentAudit {
    param(
        [string]$Target,
        [string]$OutDir,
        [string[]]$Scanners,
        [switch]$Review,
        [switch]$Validate,
        [switch]$Llm,
        [string]$LlmProfile = "xfyun",
        [int]$LlmRounds = 1,
        [int]$LlmTopN = 10,
        [string]$Mode = "standard",
        [switch]$RuntimeExecute
    )
    
    $scannerArgs = $Scanners | ForEach-Object { "--scanner", $_ }
    $allArgs = @("scan", $Target, "--out", $OutDir, "--mode", $Mode) + $scannerArgs
    
    if ($Review) { $allArgs += "--review" }
    if ($Validate) { $allArgs += "--validate" }
    if ($Llm) { $allArgs += "--llm", "--llm-profile", $LlmProfile, "--llm-rounds", $LlmRounds, "--llm-top-n", $LlmTopN }
    if ($RuntimeExecute) { $allArgs += "--runtime-execute" }
    
    Write-Host ">>> agentaudit $($allArgs -join ' ')" -ForegroundColor Cyan
    & "$ProjectRoot\.venv\Scripts\agentaudit.exe" @allArgs
    if ($LASTEXITCODE -ne 0) {
        Write-Host "WARNING: agentaudit exited with code $LASTEXITCODE" -ForegroundColor Yellow
    }
}

# ============================================================
# 实验 1: fast-20 — 20 项目快速扫描，无 LLM
# ============================================================
function Run-Fast20 {
    $outDir = "$ResultsRoot\fast-20"
    Write-Host "`n========== FAST-20 EXPERIMENT ==========" -ForegroundColor Green
    
    & "$ProjectRoot\.venv\Scripts\agentaudit.exe" batch "$ProjectRoot\targets\evaluation-20.json" `
        --out $outDir `
        --scanner rules --scanner semgrep --scanner gitleaks --scanner osv --scanner pip-audit `
        --review --validate
    
    Write-Host "FAST-20 complete. Results at: $outDir" -ForegroundColor Green
}

# ============================================================
# 实验 2: deep-5 — 5 项目深度审计 + LLM 多轮
# ============================================================
function Run-Deep5 {
    Write-Host "`n========== DEEP-5 EXPERIMENT ==========" -ForegroundColor Green
    
    # MacCMS v10 (PHP)
    Invoke-AgentAudit -Target "$TestRoot\maccms10-master" `
        -OutDir "$ResultsRoot\deep-5\maccms10" `
        -Scanners @("rules", "semgrep") `
        -Review -Validate -Llm -LlmProfile "xfyun" -LlmRounds 3 -LlmTopN 5 `
        -Mode "deep"
    
    # Django (Python)
    Invoke-AgentAudit -Target "$TestRoot\django-main" `
        -OutDir "$ResultsRoot\deep-5\django" `
        -Scanners @("rules", "semgrep", "codeql") `
        -Review -Validate -Llm -LlmProfile "xfyun" -LlmRounds 3 -LlmTopN 5 `
        -Mode "deep"
    
    # Express (JavaScript)
    Invoke-AgentAudit -Target "$TestRoot\express-master" `
        -OutDir "$ResultsRoot\deep-5\express" `
        -Scanners @("rules", "semgrep", "codeql") `
        -Review -Validate -Llm -LlmProfile "xfyun" -LlmRounds 3 -LlmTopN 5 `
        -Mode "deep"
    
    # Gogs (Go)
    Invoke-AgentAudit -Target "$TestRoot\gogs-main" `
        -OutDir "$ResultsRoot\deep-5\gogs" `
        -Scanners @("rules", "semgrep") `
        -Review -Validate -Llm -LlmProfile "xfyun" -LlmRounds 3 -LlmTopN 5 `
        -Mode "deep"
    
    # OpenVPN (C)
    $env:AGENTAUDIT_JOERN_MAX_SOURCE_FILES = "500"
    Invoke-AgentAudit -Target "$TestRoot\openvpn-master" `
        -OutDir "$ResultsRoot\deep-5\openvpn" `
        -Scanners @("rules", "semgrep", "joern") `
        -Review -Validate -Llm -LlmProfile "xfyun" -LlmRounds 3 -LlmTopN 5 `
        -Mode "deep"
    
    Write-Host "DEEP-5 complete. Results at: $ResultsRoot\deep-5" -ForegroundColor Green
}

# ============================================================
# 实验 3: runtime-3 — 3 项目 Docker 运行验证
# ============================================================
function Run-Runtime3 {
    Write-Host "`n========== RUNTIME-3 EXPERIMENT ==========" -ForegroundColor Green
    
    # Flask
    Invoke-AgentAudit -Target "$TestRoot\flask-main" `
        -OutDir "$ResultsRoot\runtime-3\flask" `
        -Scanners @("rules", "semgrep") `
        -Review -Validate -RuntimeExecute `
        -Mode "standard"
    
    # Express
    Invoke-AgentAudit -Target "$TestRoot\express-master" `
        -OutDir "$ResultsRoot\runtime-3\express" `
        -Scanners @("rules", "semgrep") `
        -Review -Validate -RuntimeExecute `
        -Mode "standard"
    
    # MacCMS v10
    Invoke-AgentAudit -Target "$TestRoot\maccms10-master" `
        -OutDir "$ResultsRoot\runtime-3\maccms10" `
        -Scanners @("rules", "semgrep") `
        -Review -Validate -RuntimeExecute `
        -Mode "standard"
    
    Write-Host "RUNTIME-3 complete. Results at: $ResultsRoot\runtime-3" -ForegroundColor Green
}

# ============================================================
# 实验 4: vulnerable-set — 历史漏洞版本评测
# ============================================================
function Run-VulnerableSet {
    Write-Host "`n========== VULNERABLE-SET EXPERIMENT ==========" -ForegroundColor Green

    $groundTruth = Get-Content "$ProjectRoot\experiments\vulnerable-set.json" -Raw | ConvertFrom-Json
    if ($groundTruth.dataset_status -ne "verified") {
        throw "Vulnerable-set is blocked: the ground truth is provisional. Verify every upstream commit and checkout each vulnerable revision before calculating Precision/Recall."
    }
    # This list is enabled only after the local paths have been replaced with
    # checked-out vulnerable revisions matching the verified ground-truth file.
    
    $vulnTargets = @(
        @{ Name = "django-cve-2023-46695"; Path = "$TestRoot\django-main"; Scanners = @("rules", "semgrep", "codeql") },
        @{ Name = "flask-cve-2023-30861"; Path = "$TestRoot\flask-main"; Scanners = @("rules", "semgrep") },
        @{ Name = "express-cve-2024-29041"; Path = "$TestRoot\express-master"; Scanners = @("rules", "semgrep", "codeql") },
        @{ Name = "curl-cve-2023-38545"; Path = "$TestRoot\curl-master"; Scanners = @("rules", "semgrep") },
        @{ Name = "gogs-cve-2022-1996"; Path = "$TestRoot\gogs-main"; Scanners = @("rules", "semgrep") },
        @{ Name = "openvpn-cve-2024-5594"; Path = "$TestRoot\openvpn-master"; Scanners = @("rules", "semgrep") },
        @{ Name = "spring-cve-2024-22243"; Path = "$TestRoot\spring-framework-main"; Scanners = @("rules", "semgrep", "codeql") },
        @{ Name = "openssl-cve-2023-5678"; Path = "$TestRoot\openssl-master"; Scanners = @("rules", "semgrep") },
        @{ Name = "redis-cve-2024-31449"; Path = "$TestRoot\redis-unstable"; Scanners = @("rules", "semgrep") },
        @{ Name = "httpd-cve-2023-41080"; Path = "$TestRoot\httpd-trunk"; Scanners = @("rules", "semgrep") }
    )
    
    foreach ($vt in $vulnTargets) {
        $scannerArgs = $vt.Scanners | ForEach-Object { "--scanner", $_ }
        Invoke-AgentAudit -Target $vt.Path `
            -OutDir "$ResultsRoot\vulnerable-set\$($vt.Name)" `
            -Scanners $vt.Scanners `
            -Review -Validate -Llm -LlmProfile "xfyun" -LlmRounds 1 -LlmTopN 10 `
            -Mode "standard"
    }
    
    Write-Host "VULNERABLE-SET complete. Results at: $ResultsRoot\vulnerable-set" -ForegroundColor Green
}

# ============================================================
# Baseline 工具独立运行
# ============================================================
function Run-Baselines {
    Write-Host "`n========== BASELINE TOOLS ==========" -ForegroundColor Green
    $baselineDir = "$ResultsRoot\baselines"
    New-Item -ItemType Directory -Force -Path $baselineDir | Out-Null
    
    $targets = @(
        @{ Name = "maccms10"; Path = "$TestRoot\maccms10-master"; Lang = "PHP" },
        @{ Name = "django"; Path = "$TestRoot\django-main"; Lang = "Python" },
        @{ Name = "flask"; Path = "$TestRoot\flask-main"; Lang = "Python" },
        @{ Name = "express"; Path = "$TestRoot\express-master"; Lang = "JavaScript" },
        @{ Name = "gogs"; Path = "$TestRoot\gogs-main"; Lang = "Go" },
        @{ Name = "openvpn"; Path = "$TestRoot\openvpn-master"; Lang = "C" },
        @{ Name = "curl"; Path = "$TestRoot\curl-master"; Lang = "C" },
        @{ Name = "spring-framework"; Path = "$TestRoot\spring-framework-main"; Lang = "Java" }
    )
    
    foreach ($t in $targets) {
        $tDir = "$baselineDir\$($t.Name)"
        New-Item -ItemType Directory -Force -Path $tDir | Out-Null
        
        # Semgrep
        Write-Host ">>> semgrep $($t.Path)" -ForegroundColor Cyan
        & "$ProjectRoot\.venv\Scripts\semgrep.EXE" scan --json --output "$tDir\semgrep.json" $($t.Path) 2>$null
        if ($LASTEXITCODE -ne 0 -and $LASTEXITCODE -ne 1) {
            Write-Host "  semgrep failed for $($t.Name)" -ForegroundColor Yellow
        }
        
        # Bandit (Python only)
        if ($t.Lang -eq "Python") {
            Write-Host ">>> bandit $($t.Path)" -ForegroundColor Cyan
            & "$ProjectRoot\.venv\Scripts\bandit.EXE" -r $($t.Path) -f json -o "$tDir\bandit.json" 2>$null
        }
        
        # Gitleaks
        Write-Host ">>> gitleaks $($t.Path)" -ForegroundColor Cyan
        & "$ProjectRoot\tools\gitleaks\gitleaks.EXE" detect --source $($t.Path) --report-format json --report-path "$tDir\gitleaks.json" 2>$null
        
        # OSV Scanner
        Write-Host ">>> osv-scanner $($t.Path)" -ForegroundColor Cyan
        & "$ProjectRoot\tools\osv-scanner\osv-scanner.EXE" --format json --output "$tDir\osv.json" -r $($t.Path) 2>$null
    }
    
    Write-Host "BASELINES complete. Results at: $baselineDir" -ForegroundColor Green
}

# ============================================================
# 主入口
# ============================================================
param(
    [ValidateSet("fast-20", "deep-5", "runtime-3", "vulnerable-set", "baselines", "all")]
    [string]$Experiment = "all"
)

. "$ProjectRoot\scripts\activate-tools.ps1"

switch ($Experiment) {
    "fast-20"       { Run-Fast20 }
    "deep-5"        { Run-Deep5 }
    "runtime-3"     { Run-Runtime3 }
    "vulnerable-set" { Run-VulnerableSet }
    "baselines"     { Run-Baselines }
    "all"           {
        Run-Fast20
        Run-Deep5
        Run-Runtime3
        Run-VulnerableSet
        Run-Baselines
    }
}
