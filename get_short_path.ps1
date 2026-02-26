$longPath = "e:\HAHA市场&产品洞察系统\frontend"
$shortPath = (New-Object -ComObject Scripting.FileSystemObject).GetFolder($longPath).ShortPath
Write-Output $shortPath