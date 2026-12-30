[CmdletBinding()]
param(
    [switch]$Install,
    [switch]$SkipAudit
)

$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $PSScriptRoot
$Python = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path $Python)) {
    $Command = Get-Command python -ErrorAction SilentlyContinue
    if (-not $Command) {
        throw "Python 3.13+ was not found. Install Python and retry."
    }
    $Python = $Command.Source
}

$Version = & $Python -c "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')"
if ($LASTEXITCODE -ne 0) { throw "Unable to query Python version." }
$Parts = $Version.Split(".")
if ([int]$Parts[0] -lt 3 -or ([int]$Parts[0] -eq 3 -and [int]$Parts[1] -lt 13)) {
    throw "AGRAT requires Python 3.13+. Detected Python $Version."
}

$env:QT_QPA_PLATFORM = "offscreen"
Push-Location $Root
try {
    if ($Install) {
        & $Python -m pip install -e ".[dev]"
        if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
    }

    $RunnerArgs = @((Join-Path $Root "scripts\ci_local.py"))
    if ($SkipAudit) { $RunnerArgs += "--skip-audit" }
    & $Python @RunnerArgs
    exit $LASTEXITCODE
}
finally {
    Pop-Location
}
