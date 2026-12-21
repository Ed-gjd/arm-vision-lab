$base = 'https://mirrors.aliyun.com/pytorch-wheels/cu118'
$dest = 'arm\wheels'
$files = @(
  'torch-2.7.1+cu118-cp312-cp312-win_amd64.whl',
  'torchvision-0.22.1+cu118-cp312-cp312-win_amd64.whl',
  'torchaudio-2.7.1+cu118-cp312-cp312-win_amd64.whl'
)
foreach ($f in $files) {
  $enc = [uri]::EscapeDataString($f).Replace('%2B', '%2B')
  $url = "$base/$enc"
  Write-Host "DOWNLOAD $url"
  & "$env:SystemRoot\System32\curl.exe" -L --retry 5 --retry-delay 3 -C - -o "$dest\$f" $url
  if ($LASTEXITCODE -ne 0) { Write-Host "FAILED: $f (exit $LASTEXITCODE)"; exit 1 }
}
Write-Host 'ALL_WHEELS_OK'
