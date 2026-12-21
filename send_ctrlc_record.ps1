$target = (Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'lerobot_record' } | Select-Object -First 1).ProcessId
if (-not $target) { 'NO_TARGET'; exit }
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class CtrlC2 {
  [DllImport("kernel32.dll", SetLastError=true)] public static extern bool FreeConsole();
  [DllImport("kernel32.dll", SetLastError=true)] public static extern bool AttachConsole(uint pid);
  [DllImport("kernel32.dll", SetLastError=true)] public static extern bool GenerateConsoleCtrlEvent(uint ev, uint pg);
}
"@
[CtrlC2]::FreeConsole() | Out-Null
if ([CtrlC2]::AttachConsole([uint32]$target)) {
  [CtrlC2]::GenerateConsoleCtrlEvent(0, 0) | Out-Null
  Start-Sleep -Milliseconds 800
  [CtrlC2]::FreeConsole() | Out-Null
  'CTRL_C_SENT to ' + $target
} else {
  'ATTACH_FAILED'
}
