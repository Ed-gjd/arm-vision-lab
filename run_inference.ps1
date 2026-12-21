$ErrorActionPreference = 'Continue'
Set-Location 'arm\finsh'
& 'miniconda3\envs\arm\python.exe' -u -m lerobot.scripts.lerobot_rollout --config_path=examples/arm/inference.yaml --policy.path=outputs/train/arm_act/checkpoints/025000/pretrained_model 2>&1 |
    Tee-Object -FilePath 'arm\inference.log'
Write-Host ''
Write-Host 'Rollout exited. Press Enter to close.'
Read-Host | Out-Null
