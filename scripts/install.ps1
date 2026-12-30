# Build Sculta from this checkout with Blood and install it (Windows x64, PowerShell 5.1 or 7).
#
#   powershell -ExecutionPolicy Bypass -File scripts\install.ps1
#
# Blood on Windows also needs Clang 16+, lld-link, the MSVC C++ Build Tools and the Windows SDK.
# The user PATH is not changed.
param(
  [string]$InstallDir = $(if ($env:SCULTA_INSTALL_DIR) { $env:SCULTA_INSTALL_DIR } else { Join-Path $env:LOCALAPPDATA "Programs\Sculta\bin" }),
  [string[]]$Programs = @("sculta", "sculta-print", "sculta-cad", "sculta-sheet", "sculta-fem"),
  [string]$Blood = $(if ($env:BLOOD) { $env:BLOOD } else { "blood" })
)
$ErrorActionPreference = "Stop"

$BloodVersion = "0.0.26"
$Releases = "https://github.com/anomalyco/blood/releases/tag/v$BloodVersion"
$Root = Split-Path -Parent $PSScriptRoot
# Relative folders are taken from where the script was started, not from the checkout.
$InstallDir = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($InstallDir)

if (-not (Get-Command $Blood -ErrorAction SilentlyContinue)) {
  throw "Blood $BloodVersion is needed: $Releases"
}
$Found = ((& $Blood --version) -split "\s+")[1]
if ($Found -ne $BloodVersion) {
  throw "Blood $BloodVersion is needed, found $Found ($Releases)"
}

$Tmp = Join-Path ([System.IO.Path]::GetTempPath()) ("sculta-" + [guid]::NewGuid())
New-Item -ItemType Directory -Path $Tmp | Out-Null
Push-Location $Root
try {
  # Build everything first, so a failed build installs nothing.
  foreach ($name in $Programs) {
    if ($name -eq "sculta") { $entry = "sculta.cli.main" }
    elseif (@("sculta-print", "sculta-cad", "sculta-sheet", "sculta-fem") -contains $name) { $entry = "sculta.$($name.Substring(7)).main" }
    else { throw "unknown program '$name'" }
    Write-Host "sculta: building $name"
    & $Blood build -o (Join-Path $Tmp "$name.exe") --release $entry
    if ($LASTEXITCODE -ne 0) { throw "building $name failed (exit $LASTEXITCODE)" }
  }
  New-Item -ItemType Directory -Path $InstallDir -Force | Out-Null
  foreach ($name in $Programs) {
    # A copy of sculta under one of the other names starts that server directly.
    $targets = if ($name -eq "sculta") { @("sculta", "sculta-mcp", "sculta-server") } else { @($name) }
    foreach ($target in $targets) {
      $path = Join-Path $InstallDir "$target.exe"
      Copy-Item (Join-Path $Tmp "$name.exe") $path -Force
      Write-Host "sculta: installed $path"
    }
  }
} finally {
  Pop-Location
  Remove-Item $Tmp -Recurse -Force -ErrorAction SilentlyContinue
}

if (-not ($env:Path -split ";" | Where-Object { $_ -eq $InstallDir })) {
  Write-Host "sculta: add $InstallDir to your PATH to run 'sculta' by name"
}
