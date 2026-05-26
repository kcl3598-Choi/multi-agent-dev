# Install Gemini CLI (Windows / PowerShell)
#
# Usage:
#   .\scripts\install-gemini.ps1
#
# Prereq: Node.js 20+ (with npm). The script verifies and aborts if missing.

[CmdletBinding()]
param(
    [switch]$Force
)

$ErrorActionPreference = 'Stop'

function Write-Step($msg) {
    Write-Host "==> $msg" -ForegroundColor Cyan
}

function Test-Cmd($name) {
    return [bool](Get-Command $name -ErrorAction SilentlyContinue)
}

Write-Step "Checking prerequisites"
if (-not (Test-Cmd 'node')) {
    throw "Node.js not found. Install Node 20+ from https://nodejs.org/ and re-run."
}
if (-not (Test-Cmd 'npm')) {
    throw "npm not found in PATH."
}

$nodeMajor = (node -v).TrimStart('v').Split('.')[0] -as [int]
if ($nodeMajor -lt 20) {
    throw "Node $nodeMajor detected. Gemini CLI requires Node 20+."
}

Write-Step "Installing @google/gemini-cli globally"
if ((Test-Cmd 'gemini') -and -not $Force) {
    Write-Host "  Already installed: $(gemini --version 2>$null)"
    Write-Host "  Use -Force to reinstall."
} else {
    npm install -g @google/gemini-cli
}

Write-Step "Verifying installation"
if (-not (Test-Cmd 'gemini')) {
    throw "Install completed but 'gemini' is not on PATH. Open a new terminal and try again."
}
Write-Host "  $(gemini --version)" -ForegroundColor Green

Write-Step "Next steps"
Write-Host "  1. Authenticate: gemini auth login"
Write-Host "  2. Test:         gemini -p 'hello'"
Write-Host "  3. Settings are in .gemini\settings.json (model: gemini-3-pro-preview)"
Write-Host ""
Write-Host "Done." -ForegroundColor Green
