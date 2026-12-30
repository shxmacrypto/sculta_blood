# Build Sculta from this checkout with Blood and install it (Windows x64, PowerShell 5.1 or 7).
#
#   powershell -ExecutionPolicy Bypass -File scripts\install.ps1
#
# Blood on Windows also needs Clang 16+, lld-link, the MSVC C++ Build Tools and the Windows SDK.
# The user PATH is not changed. With Python 3 the programs are the smallest ones; -Build fast makes
# larger ones that run a little faster.
param(
  [string]$InstallDir = $(if ($env:SCULTA_INSTALL_DIR) { $env:SCULTA_INSTALL_DIR } else { Join-Path $env:LOCALAPPDATA "Programs\Sculta\bin" }),
  [string[]]$Programs = @("sculta", "sculta-print", "sculta-cad", "sculta-sheet", "sculta-fem"),
  [string]$Blood = $(if ($env:BLOOD) { $env:BLOOD } else { "blood" }),
  [ValidateSet("small", "fast")][string]$Build = $(if ($env:SCULTA_BUILD) { $env:SCULTA_BUILD } else { "small" })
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

# "python" may be the Microsoft Store placeholder, so it has to run.
$Python = $null
if ($Build -eq "small") {
  foreach ($p in @("python", "python3", "py")) {
    if (-not (Get-Command $p -ErrorAction SilentlyContinue)) { continue }
    try { $answer = & $p -c "import sys; print(sys.version_info >= (3, 8))" } catch { continue }
    if ($answer -eq "True") { $Python = $p; break }
  }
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
    $file = Join-Path $Tmp "$name.exe"
    $small = $false
    if ($Python) {
      $env:BLOOD = $Blood
      & $Python (Join-Path $PSScriptRoot "build_small.py") $entry $file
      $small = $LASTEXITCODE -eq 0
    }
    if ($small) { continue }
    if ($Build -eq "small") { Write-Host "sculta: the small build did not work here, making a larger one" }
    & $Blood build -o $file --release $entry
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
