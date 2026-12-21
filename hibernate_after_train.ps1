# Wait for lerobot_train to appear, then wait for it to exit, then hibernate.
$deadline = (Get-Date).AddMinutes(5)
$seen = $false
while ((Get-Date) -lt $deadline) {
    $p = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'lerobot_train' }
    if ($p) { $seen = $true; break }
    Start-Sleep -Seconds 5
}
if (-not $seen) {
    'TRAIN_NOT_STARTED'
    exit 1
}
while ($true) {
    $p = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'lerobot_train' }
    if (-not $p) { break }
    Start-Sleep -Seconds 60
}
"HIBERNATE_NOW $(Get-Date -Format o)" | Out-File 'arm\hibernate.log' -Append
shutdown /h
