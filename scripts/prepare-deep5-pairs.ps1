param(
    [switch]$Refresh
)

$ErrorActionPreference = "Stop"
Set-StrictMode -Version Latest

$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$ManifestPath = Join-Path $RepoRoot "targets\evaluation-deep-5-pairs.json"
$GroundTruthRoot = Join-Path $RepoRoot "datasets\ground-truth"
$SourcesRoot = Join-Path $GroundTruthRoot "sources"
$CheckoutsRoot = Join-Path $GroundTruthRoot "checkouts"
$ResolvedPath = Join-Path $GroundTruthRoot "resolved-versions.json"

$manifest = Get-Content -Raw -Encoding UTF8 -LiteralPath $ManifestPath | ConvertFrom-Json
New-Item -ItemType Directory -Force -Path $SourcesRoot, $CheckoutsRoot | Out-Null

$groups = $manifest.targets | Group-Object pair_id
$resolved = @()

foreach ($group in $groups) {
    $first = $group.Group[0]
    $slug = ($group.Name -replace "-cve-.*$", "") -replace "[^a-zA-Z0-9._-]", "-"
    $source = Join-Path $SourcesRoot $slug

    if (-not (Test-Path -LiteralPath $source)) {
        Write-Host "Cloning $($first.url) -> $source" -ForegroundColor Cyan
        git clone --filter=blob:none --no-checkout $first.url $source
        if ($LASTEXITCODE -ne 0) { throw "git clone failed for $($first.url)" }
    }

    if ($Refresh) {
        git -C $source fetch --tags --force
        if ($LASTEXITCODE -ne 0) { throw "git fetch failed for $source" }
    }

    foreach ($target in $group.Group) {
        $checkout = [IO.Path]::GetFullPath(
            (Join-Path (Split-Path -Parent $ManifestPath) $target.local_path)
        )
        $expected = (git -C $source rev-parse "$($target.tag)^{commit}").Trim()
        if ($LASTEXITCODE -ne 0 -or -not $expected) {
            git -C $source fetch --depth 1 origin "refs/tags/$($target.tag):refs/tags/$($target.tag)"
            if ($LASTEXITCODE -ne 0) { throw "Unable to fetch tag $($target.tag)" }
            $expected = (git -C $source rev-parse "$($target.tag)^{commit}").Trim()
        }

        if (-not (Test-Path -LiteralPath $checkout)) {
            Write-Host "Creating $($target.version_role) checkout $($target.tag)" -ForegroundColor Cyan
            git -C $source worktree add --detach $checkout $target.tag
            if ($LASTEXITCODE -ne 0) { throw "git worktree add failed for $($target.tag)" }
        }

        $actual = (git -C $checkout rev-parse HEAD).Trim()
        $tree = (git -C $checkout rev-parse "HEAD^{tree}").Trim()
        $dirty = [bool](git -C $checkout status --porcelain)
        if ($actual -ne $expected) {
            throw "Checkout mismatch for $($target.name): expected $expected, got $actual"
        }
        if ($dirty) {
            throw "Ground-truth checkout is dirty: $checkout"
        }

        $resolved += [ordered]@{
            name = $target.name
            pair_id = $target.pair_id
            version_role = $target.version_role
            tag = $target.tag
            commit = $actual
            tree_sha = $tree
            local_path = $checkout
            advisory = $target.advisory
            clean = $true
        }
        Write-Host "Verified $($target.name): $actual" -ForegroundColor Green
    }
}

$resolvedJson = [ordered]@{
    schema_version = 1
    generated_at = (Get-Date).ToUniversalTime().ToString("o")
    manifest = $ManifestPath
    targets = $resolved
} | ConvertTo-Json -Depth 6
[IO.File]::WriteAllText(
    $ResolvedPath,
    $resolvedJson,
    [Text.UTF8Encoding]::new($false)
)

Write-Host "Resolved version evidence: $ResolvedPath" -ForegroundColor Green
