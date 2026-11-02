# trash.ps1 - 安全删除：移入系统回收站，永不永久删除
# 用法: powershell -NoProfile -ExecutionPolicy Bypass -File trash.ps1 -Path "D:\xxx\file.txt" [-ThresholdMB 2048]
#
# 实现要点（2026-11-02 修正）:
#   原版用 Microsoft.VisualBasic.FileIO.FileSystem + RecycleOption.SendToRecycleBin。
#   在 Session 0（非交互式 / 无 Explorer）下该 API 会静默降级为永久删除，
#   造成不可逆数据丢失。改为直接调用 shell32!SHFileOperation + FOF_ALLOWUNDO，
#   已实测在 Session 0 下仍能正确写入 $Recycle.Bin。
#
# 退出码: 0 成功入回收站 / 2 体积超限已终止 / 1 出错 / 3 删除后文件仍存在（已阻止）

param(
    [Parameter(Mandatory = $true, ValueFromPipeline = $true)]
    [string[]]$Path,
    [int]$ThresholdMB = 0
)

$ErrorActionPreference = 'Stop'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8

$dll = Join-Path $PSScriptRoot 'RecycleBin.dll'
if (-not (Test-Path $dll)) {
    $cs = Join-Path $PSScriptRoot 'RecycleBin.cs'
    if (-not (Test-Path $cs)) { Write-Error "missing RecycleBin.cs / RecycleBin.dll"; exit 1 }
    $csc = Get-ChildItem "$env:WINDIR\Microsoft.NET\Framework64\v4*\csc.exe" -ErrorAction SilentlyContinue | Select-Object -First 1
    if (-not $csc) { Write-Error "csc.exe not found"; exit 1 }
    & $csc.FullName /target:library /out:$dll /nologo $cs | Out-Null
}
Add-Type -Path $dll

function Get-RecycleBinLimitMB {
    try {
        $vol = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='$($env:SystemDrive.TrimEnd(':')):'"
        $sizeGB = [math]::Round($vol.Size / 1GB, 0)
        if ($sizeGB -le 40) { $pct = 0.05 } else { $pct = 0.10 }
        return [int]($sizeGB * 1024 * $pct)
    } catch { return 1024 }
}

if ($ThresholdMB -le 0) { $ThresholdMB = Get-RecycleBinLimitMB }

$exit = 0
foreach ($p in $Path) {
    $item = Get-Item -LiteralPath $p -Force -ErrorAction SilentlyContinue
    if (-not $item) { Write-Warning "SKIP not found: $p"; continue }

    if ($item.PSIsContainer) {
        $sum = (Get-ChildItem -LiteralPath $p -Recurse -Force -File -ErrorAction SilentlyContinue | Measure-Object Length -Sum).Sum
        if (-not $sum) { $sum = 0 }
        $sizeMB = [math]::Round($sum / 1MB, 2)
    } else {
        $sizeMB = [math]::Round($item.Length / 1MB, 2)
    }

    if ($sizeMB -gt $ThresholdMB) {
        Write-Output "ABORT|$($item.FullName)|$sizeMB|$ThresholdMB"
        Write-Warning "TOO BIG ($sizeMB MB > $ThresholdMB MB), aborted: $p"
        $exit = 2
        continue
    }

    try {
        $rc = [RecycleBin]::Delete($item.FullName)
        if ($rc -ne 0) {
            Write-Warning "SHFileOperation failed (code=$rc): $p"
            $exit = 1
            continue
        }
        if (Test-Path -LiteralPath $p) {
            Write-Warning "STILL EXISTS after delete, blocked: $p"
            $exit = 3
            continue
        }
        Write-Output "RECYCLED|$($item.FullName)|$sizeMB"
    } catch {
        Write-Warning "FAILED: $p -> $($_.Exception.Message)"
        $exit = 1
    }
}
exit $exit
