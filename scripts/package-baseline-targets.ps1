param(
    [string]$Manifest = "targets\evaluation-baseline-3-pairs.json",
    [string]$Output = "datasets\ground-truth\baseline-zips"
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$ManifestPath = [IO.Path]::GetFullPath((Join-Path $RepoRoot $Manifest))
$OutputRoot = [IO.Path]::GetFullPath((Join-Path $RepoRoot $Output))
$data = Get-Content -Raw -Encoding UTF8 -LiteralPath $ManifestPath | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path $OutputRoot | Out-Null

foreach ($target in $data.targets) {
    $source = [IO.Path]::GetFullPath(
        (Join-Path (Split-Path -Parent $ManifestPath) $target.local_path)
    )
    if (-not (Test-Path -LiteralPath $source)) {
        throw "Target checkout is missing: $source"
    }
    $slug = ($target.name.ToLowerInvariant() -replace "[^a-z0-9._-]+", "-").Trim("-")
    $zip = Join-Path $OutputRoot "$slug.zip"
    if (Test-Path -LiteralPath $zip) {
        throw "Package already exists; delete it explicitly or choose a new output directory: $zip"
    }

    Write-Host "Packaging $($target.name) -> $zip" -ForegroundColor Cyan
    $items = Get-ChildItem -LiteralPath $source -Force |
        Where-Object Name -ne ".git" |
        Select-Object -ExpandProperty FullName
    Compress-Archive -LiteralPath $items -DestinationPath $zip -CompressionLevel Optimal
}

Write-Host "Baseline ZIP packages: $OutputRoot" -ForegroundColor Green
