# Pre-warm Trivy DB into configured cache dir
Param(
    [string]$VenvScripts = "$PSScriptRoot\..\.venv\Scripts",
    [string]$CacheDir = "..\temp_repos\.trivy_cache"
)

# Allow override via environment
if($env:SENTINEL_VENV_SCRIPTS){ $VenvScripts = $env:SENTINEL_VENV_SCRIPTS }
if($env:SENTINEL_TRIVY_CACHE_DIR){ $CacheDir = $env:SENTINEL_TRIVY_CACHE_DIR }

$trivy = Join-Path $VenvScripts 'trivy.exe'
if(-not (Test-Path $trivy)){
    Write-Host "trivy not found at $trivy. Try installing trivy and ensure it's on PATH or specify SENTINEL_VENV_SCRIPTS."
    exit 1
}

Write-Host "Pre-warming trivy DB into $CacheDir using $trivy"
New-Item -ItemType Directory -Path $CacheDir -Force | Out-Null
& $trivy --download-db-only --cache-dir $CacheDir 2>&1 | Write-Host
Write-Host "Pre-warm complete"
