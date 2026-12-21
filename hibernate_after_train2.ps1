# Wait for lerobot_train to appear (<=5 min), then for it to exit.
# Hibernate only if the run lasted >= 10 minutes (avoid sleeping on an early crash).
$deadline = (Get-Date).AddMinutes(5)
$seenAt = $null
while ((Get-Date) -lt $deadline) {
    $p = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'lerobot_train' }
    if ($p) { $seenAt = Get-Date; break }
    Start-Sleep -Seconds 5
}
if (-not $seenAt) {
    "NO_TRAIN $(Get-Date -Format o)" | Out-File 'arm\hibernate.log' -Append
    exit 1
}
"TRAIN_SEEN $(Get-Date -Format o)" | Out-File 'arm\hibernate.log' -Append
while ($true) {
    $p = Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'lerobot_train' }
    if (-not $p) { break }
    Start-Sleep -Seconds 60
}
$mins = [math]::Round(((Get-Date) - $seenAt).TotalMinutes, 1)
"TRAIN_EXITED after ${mins} min $(Get-Date -Format o)" | Out-File 'arm\hibernate.log' -Append
if ($mins -ge 10) {
    "HIBERNATE $(Get-Date -Format o)" | Out-File 'arm\hibernate.log' -Append
    shutdown /h
} else {
    "NO_HIBERNATE_EARLY_EXIT" | Out-File 'arm\hibernate.log' -Append
}
