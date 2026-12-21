$ErrorActionPreference = 'Continue'
& 'miniconda3\envs\arm\python.exe' -m pip install --find-links https://mirrors.aliyun.com/pytorch-wheels/cu118/ --index-url https://pypi.tuna.tsinghua.edu.cn/simple torch==2.7.1 torchvision==0.22.1 torchaudio==2.7.1 2>&1 |
    Tee-Object -FilePath 'arm\torch_install.log'
Write-Host ''
Write-Host 'torch install exited. Press Enter to close.'
Read-Host | Out-Null
