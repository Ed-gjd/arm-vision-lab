$ErrorActionPreference = 'Continue'
Set-Location 'arm\finsh'
& 'miniconda3\envs\arm\python.exe' -u -m lerobot.scripts.lerobot_teleoperate --config_path=examples/arm/teleoperate.yaml 2>&1 |
    Tee-Object -FilePath 'arm\teleop.log'
Write-Host ''
Write-Host 'Teleop exited. Press Enter to close.'
Read-Host | Out-Null
