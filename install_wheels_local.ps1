$ErrorActionPreference = 'Continue'
$w = 'arm\wheels'
& 'miniconda3\envs\arm\python.exe' -m pip install --no-deps `
    "$w\torch-2.7.1+cu118-cp312-cp312-win_amd64.whl" `
    "$w\torchvision-0.22.1+cu118-cp312-cp312-win_amd64.whl" `
    "$w\torchaudio-2.7.1+cu118-cp312-cp312-win_amd64.whl" 2>&1 |
    Tee-Object -FilePath 'arm\torch_install.log'
& 'miniconda3\envs\arm\python.exe' -c "import torch; print('TORCH', torch.__version__, 'CUDA', torch.version.cuda, 'AVAIL', torch.cuda.is_available())" 2>&1 |
    Tee-Object -FilePath 'arm\torch_check.log' -Append
Write-Host 'INSTALL_DONE'
