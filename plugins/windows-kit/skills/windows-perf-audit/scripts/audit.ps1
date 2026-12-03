# Read-only snapshot of what is using this PC: RAM context, private memory by app (WebView2 and Edge helpers
# attributed to the app that hosts them), GPU 3D engine use by app, CPU over a short window, and WebView2 GPU mode.
# powershell -ExecutionPolicy Bypass -File audit.ps1 [-Seconds 5] [-Top 15]
param([int]$Seconds = 5, [int]$Top = 15)
$ErrorActionPreference = 'SilentlyContinue'

$os = Get-CimInstance Win32_OperatingSystem
$tot = $os.TotalVisibleMemorySize / 1MB; $free = $os.FreePhysicalMemory / 1MB
'RAM  {0:N1} of {1:N1} GB in use ({2:P0})' -f ($tot - $free), $tot, (($tot - $free) / $tot)
$c = (Get-Counter '\Memory\Committed Bytes', '\Memory\Commit Limit', '\Memory\Cache Bytes', '\Memory\Standby Cache Normal Priority Bytes').CounterSamples
'Commit {0:N1} of {1:N1} GB | cache {2:N1} GB | standby {3:N1} GB (standby is reusable at once)' -f ($c[0].CookedValue / 1GB), ($c[1].CookedValue / 1GB), ($c[2].CookedValue / 1GB), ($c[3].CookedValue / 1GB)

# who owns each process: WebView2 children name their host with --webview-exe-name; Edge helpers count as Edge
$procs = Get-CimInstance Win32_Process | Select-Object ProcessId, ParentProcessId, Name, CommandLine
$byPid = @{}; $procs | ForEach-Object { $byPid[[int]$_.ProcessId] = $_ }
function Get-Owner($p) {
  if ($p.Name -eq 'msedgewebview2.exe') {
    if ($p.CommandLine -match '--webview-exe-name=([^\s"]+)') { return "WebView2 | $($matches[1])" }
    $q = $p; for ($i = 0; $i -lt 6 -and $q; $i++) { $q = $byPid[[int]$q.ParentProcessId]; if ($q -and $q.Name -ne 'msedgewebview2.exe') { return "WebView2 | $($q.Name)" } }
    return 'WebView2 | ?'
  }
  return $p.Name
}
$owner = @{}; $procs | ForEach-Object { $owner[[int]$_.ProcessId] = Get-Owner $_ }

''
'Private memory by app (MB) | working set in brackets'
Get-Process | Group-Object { $o = $owner[$_.Id]; if ($o) { $o } else { $_.ProcessName + '.exe' } } | ForEach-Object {
  [pscustomobject]@{ App = $_.Name; N = $_.Count; Private = ($_.Group | Measure-Object PrivateMemorySize64 -Sum).Sum / 1MB; WS = ($_.Group | Measure-Object WorkingSet64 -Sum).Sum / 1MB }
} | Sort-Object Private -Descending | Select-Object -First $Top | ForEach-Object { '{0,-40} {1,3} proc {2,7:N0} ({3:N0})' -f $_.App, $_.N, $_.Private, $_.WS }

''
"GPU 3D engine by app (% of the GPU, mean of $Seconds samples)"
$s = (Get-Counter '\GPU Engine(*engtype_3D)\Utilization Percentage' -SampleInterval 1 -MaxSamples $Seconds).CounterSamples
$s | Where-Object { $_.InstanceName -match 'pid_(\d+)_' } | ForEach-Object {
  $null = $_.InstanceName -match 'pid_(\d+)_'; $id = [int]$matches[1]
  [pscustomobject]@{ App = $(if ($owner[$id]) { $owner[$id] } else { "pid $id" }); V = $_.CookedValue / $Seconds }
} | Group-Object App | ForEach-Object { [pscustomobject]@{ App = $_.Name; Gpu = ($_.Group | Measure-Object V -Sum).Sum } } |
  Where-Object Gpu -gt 0.2 | Sort-Object Gpu -Descending | Select-Object -First $Top | ForEach-Object { '{0,-40} {1,5:N1}%' -f $_.App, $_.Gpu }

''
"CPU by app over $Seconds s (% of all cores)"
$a = @{}; Get-Process | ForEach-Object { $a[$_.Id] = $_.CPU }
Start-Sleep -Seconds $Seconds
$n = [Environment]::ProcessorCount
Get-Process | ForEach-Object { if ($a.ContainsKey($_.Id) -and $_.CPU -ne $null) {
  [pscustomobject]@{ App = $(if ($owner[$_.Id]) { $owner[$_.Id] } else { $_.ProcessName }); C = ($_.CPU - $a[$_.Id]) / $Seconds / $n * 100 } } } |
  Group-Object App | ForEach-Object { [pscustomobject]@{ App = $_.Name; Cpu = ($_.Group | Measure-Object C -Sum).Sum } } |
  Where-Object Cpu -gt 0.3 | Sort-Object Cpu -Descending | Select-Object -First $Top | ForEach-Object { '{0,-40} {1,5:N1}%' -f $_.App, $_.Cpu }

''
'WebView2 GPU processes (use-gl=disabled means software rendering: restart the host app)'
$procs | Where-Object { $_.Name -eq 'msedgewebview2.exe' -and $_.CommandLine -match '--type=gpu-process' } | ForEach-Object {
  $mode = if ($_.CommandLine -match '--use-gl=disabled') { 'SOFTWARE' } elseif ($_.CommandLine -match '--use-angle=(\w+)') { "hardware ($($matches[1]))" } else { 'hardware?' }
  '{0,-40} {1}' -f $owner[[int]$_.ProcessId], $mode
}
