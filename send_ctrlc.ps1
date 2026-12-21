$target = (Get-CimInstance Win32_Process -Filter "Name='python.exe'" | Where-Object { $_.CommandLine -match 'teleoperate' } | Select-Object -First 1).ProcessId
if (-not $target) { 'NO_TARGET'; exit }
Add-Type @"
using System;
using System.Runtime.InteropServices;
public class CtrlC {
  [DllImport("kernel32.dll", SetLastError=true)] public static extern bool FreeConsole();
  [DllImport("kernel32.dll", SetLastError=true)] public static extern bool AttachConsole(uint pid);
  [DllImport("kernel32.dll", SetLastError=true)] public static extern bool GenerateConsoleCtrlEvent(uint ev, uint pg);
}
"@
[CtrlC]::FreeConsole() | Out-Null
if ([CtrlC]::AttachConsole([uint32]$target)) {
  [CtrlC]::GenerateConsoleCtrlEvent(0, 0) | Out-Null
  Start-Sleep -Milliseconds 600
  [CtrlC]::FreeConsole() | Out-Null
  'CTRL_C_SENT to ' + $target
} else {
  'ATTACH_FAILED'
}
