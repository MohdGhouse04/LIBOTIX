$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath (Join-Path $PSScriptRoot '..')

if (-not (Test-Path -LiteralPath 'reference/api/tests/validate_contracts.py' -PathType Leaf)) {
    Write-Host 'FAIL: contract validation (missing reference/api/tests/validate_contracts.py)'
    Write-Host 'NOT RUN: mock tests'
    exit 1
}
try {
    & python reference/api/tests/validate_contracts.py
    if ($LASTEXITCODE -ne 0) { throw 'Contract validation failed' }
    Write-Host 'PASS: contract validation'
} catch {
    Write-Host 'FAIL: contract validation'
    Write-Host 'NOT RUN: mock tests'
    exit 1
}
if (-not (Test-Path -LiteralPath 'reference/api/tests/test_mock.py' -PathType Leaf)) {
    Write-Host 'FAIL: mock tests (missing reference/api/tests/test_mock.py)'
    exit 1
}
try {
    & python -m pytest -q reference/api/tests/test_mock.py
    if ($LASTEXITCODE -ne 0) { throw 'Mock tests failed' }
    Write-Host 'PASS: mock tests'
} catch {
    Write-Host 'FAIL: mock tests'
    exit 1
}
