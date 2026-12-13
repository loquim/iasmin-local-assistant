$ErrorActionPreference = "Stop"

$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
Set-Location $ProjectRoot

$LocalPython = Join-Path $ProjectRoot ".venv\Scripts\python.exe"
if (Test-Path $LocalPython) {
    & $LocalPython -m core.cli
    exit $LASTEXITCODE
}

Write-Host "O ambiente Python exclusivo da Iasmin ainda não foi criado." -ForegroundColor Yellow
Write-Host "No PowerShell, execute:"
Write-Host "  py -3.11 -m venv .venv"
Write-Host "Depois execute novamente este inicializador."
exit 1
