$ErrorActionPreference = 'Stop'

if (Get-Command python -ErrorAction SilentlyContinue) {
    & python (Join-Path $PSScriptRoot 'scripts/install_git_hook.py')
} elseif (Get-Command py -ErrorAction SilentlyContinue) {
    & py -3 (Join-Path $PSScriptRoot 'scripts/install_git_hook.py')
} elseif (Get-Command python3 -ErrorAction SilentlyContinue) {
    & python3 (Join-Path $PSScriptRoot 'scripts/install_git_hook.py')
} else {
    Write-Error 'Python 3.8+ is required.'
}

exit $LASTEXITCODE
