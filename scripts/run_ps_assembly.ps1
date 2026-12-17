<#
.SYNOPSIS
  驱动本地 Adobe Photoshop CC 2019+ 根据 manifest JSON 装配可编辑连图 PSD 并导出切片。
.EXAMPLE
  .\run_ps_assembly.ps1 -ManifestPath "D:\A+_Asset_Library\01_款式专属资产_BySKU\27SS_ZFSW0776\05_LAYOUT_画布分层与清单\mobile_manifest.json"
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$ManifestPath
)

$ErrorActionPreference = "Stop"
$resolvedManifest = (Resolve-Path $ManifestPath).Path.Replace('\', '/')
$jsxLib = (Join-Path $PSScriptRoot "assemble_ps_seamless.jsx").Replace('\', '/')

if (-not (Test-Path $jsxLib)) {
    throw "Missing assembler script: $jsxLib"
}

$runnerJsx = Join-Path $env:TEMP ("run_ps_aplus_" + [Guid]::NewGuid().ToString("N") + ".jsx")
@"
#include "$jsxLib"
buildSeamlessFromManifest("$resolvedManifest");
"@ | Set-Content -Path $runnerJsx -Encoding UTF8

try {
    $ps = New-Object -ComObject Photoshop.Application
    $ps.DisplayDialogs = 3
    while ($ps.Documents.Count -gt 0) { $ps.Documents.Item(1).Close(2) }
    $result = $ps.DoJavaScriptFile($runnerJsx)
    while ($ps.Documents.Count -gt 0) { $ps.Documents.Item(1).Close(2) }
    Write-Host "[PS RESULT] $result"
}
finally {
    if (Test-Path $runnerJsx) { Remove-Item $runnerJsx -Force -ErrorAction SilentlyContinue }
}
