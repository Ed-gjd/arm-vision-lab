$ErrorActionPreference = 'Continue'
& 'miniconda3\envs\arm\python.exe' -m pip install torch==2.7.1 torchvision==0.22.1 torchaudio==2.7.1 --index-url https://download.pytorch.org/whl/cu118 2>&1 |
    Tee-Object -FilePath 'arm\torch_install.log'
Write-Host ''
Write-Host 'torch install exited. Press Enter to close.'
Read-Host | Out-Null
