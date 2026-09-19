$ErrorActionPreference = "Stop"

$ProjectRoot = Split-Path -Parent $PSScriptRoot
$ToolsRoot = Join-Path $ProjectRoot "tools"
$DownloadRoot = Join-Path $ToolsRoot "_downloads"
$CodeqlRoot = Join-Path $ToolsRoot "codeql"
$JoernRoot = Join-Path $ToolsRoot "joern"

New-Item -ItemType Directory -Force -Path $ToolsRoot | Out-Null
New-Item -ItemType Directory -Force -Path $DownloadRoot | Out-Null

function Get-LatestReleaseAsset {
    param(
        [Parameter(Mandatory = $true)][string]$Repository,
        [Parameter(Mandatory = $true)][string]$Pattern
    )
    $release = Invoke-RestMethod -Uri "https://api.github.com/repos/$Repository/releases/latest" -Headers @{ "User-Agent" = "AgentAudit" }
    $asset = $release.assets | Where-Object { $_.name -match $Pattern } | Select-Object -First 1
    if (-not $asset) {
        throw "No release asset matching '$Pattern' found in $Repository latest release $($release.tag_name)."
    }
    return [PSCustomObject]@{
        Name = $asset.name
        Url = $asset.browser_download_url
        Tag = $release.tag_name
    }
}

function Download-File {
    param(
        [Parameter(Mandatory = $true)][string]$Url,
        [Parameter(Mandatory = $true)][string]$OutFile
    )
    Write-Host "Downloading $Url"
    Invoke-WebRequest -Uri $Url -OutFile $OutFile -Headers @{ "User-Agent" = "AgentAudit" }
}

function Install-CodeQL {
    if (Test-Path (Join-Path $CodeqlRoot "codeql.exe")) {
        Write-Host "CodeQL already installed at $CodeqlRoot"
        return
    }
    $asset = Get-LatestReleaseAsset -Repository "github/codeql-cli-binaries" -Pattern "codeql-win64\.zip$"
    $zipPath = Join-Path $DownloadRoot $asset.Name
    Download-File -Url $asset.Url -OutFile $zipPath
    Expand-Archive -Path $zipPath -DestinationPath $ToolsRoot -Force
    if (-not (Test-Path (Join-Path $CodeqlRoot "codeql.exe"))) {
        throw "CodeQL extraction completed but codeql.exe was not found at $CodeqlRoot."
    }
    Write-Host "Installed CodeQL $($asset.Tag) at $CodeqlRoot"
}

function Install-Joern {
    if ((Test-Path (Join-Path $JoernRoot "joern-parse.bat")) -or (Test-Path (Join-Path $JoernRoot "bin\joern-parse.bat"))) {
        Write-Host "Joern already installed at $JoernRoot"
        return
    }
    $release = Invoke-RestMethod -Uri "https://api.github.com/repos/joernio/joern/releases/latest" -Headers @{ "User-Agent" = "AgentAudit" }
    $asset = $release.assets | Where-Object { $_.name -match "joern.*(cli)?\.(zip|tgz|tar\.gz)$" } | Select-Object -First 1
    if (-not $asset) {
        Write-Warning "Could not find a downloadable Joern CLI archive in latest release $($release.tag_name). Install Joern manually into $JoernRoot."
        return
    }
    $archivePath = Join-Path $DownloadRoot $asset.name
    Download-File -Url $asset.browser_download_url -OutFile $archivePath
    New-Item -ItemType Directory -Force -Path $JoernRoot | Out-Null
    if ($asset.name -match "\.zip$") {
        Expand-Archive -Path $archivePath -DestinationPath $JoernRoot -Force
    } else {
        tar -xf $archivePath -C $JoernRoot
    }
    Write-Host "Installed Joern $($release.tag_name) under $JoernRoot"
}

Install-CodeQL
Install-Joern

Write-Host "Done. Run scripts\activate-tools.ps1 in a new PowerShell session to add tools to PATH."
