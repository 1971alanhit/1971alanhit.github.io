# trash.ps1 - 安全删除：移入系统回收站，永不永久删除
# 用法: powershell -NoProfile -ExecutionPolicy Bypass -File trash.ps1 -Path "D:\xxx\file.txt" [-ThresholdMB 2048]
# 说明:
#   - 经由 Microsoft.VisualBasic.FileIO.FileSystem::DeleteFile / DeleteDirectory + RecycleOption.SendToRecycleBin
#   - 超过回收站可用容量时拒绝删除并退出码 2，不会静默永久删除
#   - 退出码: 0 成功入回收站 / 2 体积超限已终止 / 1 出错

param(
    [Parameter(Mandatory = $true, ValueFromPipeline = $true)]
    [string[]]$Path,
    [int]$ThresholdMB = 0   # 0 = 自动取回收站当前可用上限
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName Microsoft.VisualBasic

function Get-RecycleBinLimitMB {
    # 回收站默认上限为卷容量的 5%（<40GB 卷）或 10%（>40GB 卷），此处取保守估计
    try {
        $drive = (Get-Item $env:SystemDrive).PSDrive
        $vol = Get-CimInstance Win32_LogicalDisk -Filter "DeviceID='$($drive.Name):'"
        $sizeGB = [math]::Round($vol.Size / 1GB, 0)
        if ($sizeGB -le 40) { $pct = 0.05 } else { $pct = 0.10 }
        return [int]($sizeGB * 1024 * $pct)
    } catch { return 1024 }
}

if ($ThresholdMB -le 0) { $ThresholdMB = Get-RecycleBinLimitMB }

$exit = 0
foreach ($p in $Path) {
    $item = Get-Item -LiteralPath $p -Force -ErrorAction SilentlyContinue
    if (-not $item) { Write-Warning "跳过（不存在）: $p"; continue }

    $sizeMB = 0
    if ($item.PSIsContainer) {
        $sizeMB = [math]::Round(((Get-ChildItem -LiteralPath $p -Recurse -Force -File -ErrorAction SilentlyContinue |
                    Measure-Object Length -Sum).Sum) / 1MB, 2)
    } else { $sizeMB = [math]::Round($item.Length / 1MB, 2) }

    if ($sizeMB -gt $ThresholdMB) {
        Write-Output "ABORT|$p|$sizeMB|$ThresholdMB"
        Write-Warning "体积 $sizeMB MB 超过回收站上限 $ThresholdMB MB，已终止删除: $p"
        $exit = 2
        continue
    }

    try {
        if ($item.PSIsContainer) {
            [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteDirectory(
                $item.FullName,
                [Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,
                [Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin)
        } else {
            [Microsoft.VisualBasic.FileIO.FileSystem]::DeleteFile(
                $item.FullName,
                [Microsoft.VisualBasic.FileIO.UIOption]::OnlyErrorDialogs,
                [Microsoft.VisualBasic.FileIO.RecycleOption]::SendToRecycleBin)
        }
        Write-Output "RECYCLED|$p|$sizeMB"
    } catch {
        Write-Warning "入回收站失败: $p -> $($_.Exception.Message)"
        $exit = 1
    }
}
exit $exit
