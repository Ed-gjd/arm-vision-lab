$ErrorActionPreference = 'Continue'
Set-Location 'arm\finsh'
& 'miniconda3\envs\arm\python.exe' -u -m lerobot.scripts.lerobot_record --config_path=examples/arm/record.yaml 2>&1 |
    Tee-Object -FilePath 'arm\record.log'
Write-Host ''
Write-Host 'Record exited. Press Enter to close.'
Read-Host | Out-Null
