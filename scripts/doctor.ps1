#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Health check for the AI-Studio workstation. Read-only: reports, never repairs.
.EXAMPLE
  pwsh doctor.ps1            # fast checks
  pwsh doctor.ps1 -Deep      # also re-run MCP handshakes (slower)
#>
param([switch]$Deep)
Import-Module (Join-Path $PSScriptRoot 'studio.psm1') -Force
$root = Get-StudioRoot
$fail = 0
function Line($ok, $name, $detail) {
    if (-not $ok) { $script:fail++ }
    "{0} {1,-26} {2}" -f $(if ($ok) { '[ OK ]' } else { '[FAIL]' }), $name, $detail
}

"=== AI-STUDIO doctor  ($(Get-StudioUtcNow)) ==="

# 1. layout
foreach ($d in 'scripts','registry','locks','handoff','outputs','logs','mcp') {
    $p = Join-Path $root $d
    Line (Test-Path $p) "dir:$d" $(if (Test-Path $p) { 'present' } else { 'MISSING' })
}

# 2. shared skill store and agent junctions
$store = 'C:\Users\Lenovo\.agents\skills'
if (Test-Path $store) {
    $n = (Get-ChildItem $store -Directory).Count
    Line ($n -gt 0) 'skill-store' "$n skills at $store"
} else { Line $false 'skill-store' 'MISSING canonical store' }

foreach ($a in @(
    @{n='grok'; p='C:\Users\Lenovo\.grok\skills'},
    @{n='claude'; p='C:\Users\Lenovo\.claude\skills'},
    @{n='codex'; p='C:\Users\Lenovo\.codex\skills'},
    @{n='workbuddy'; p='C:\Users\Lenovo\.workbuddy\skills'},
    @{n='doubao'; p='C:\Users\Lenovo\.doubao\skills'})) {
    if (Test-Path $a.p) {
        $c = (Get-ChildItem $a.p -Directory -Force | Where-Object { -not $_.Name.StartsWith('.') }).Count
        $j = (Get-ChildItem $a.p -Force | Where-Object { $_.LinkType }).Count
        Line $true "skills:$($a.n)" "$c entries, $j junctioned"
    } else { Line $false "skills:$($a.n)" 'missing dir' }
}

# 3. GPU and video backend
$smi = Get-Command nvidia-smi -ErrorAction SilentlyContinue
if ($smi) {
    $q = & nvidia-smi --query-gpu=name,memory.total,memory.used --format=csv,noheader
    Line $true 'gpu' ($q -join ' ')
} else { Line $false 'gpu' 'nvidia-smi not found' }

try {
    $st = Invoke-RestMethod 'http://127.0.0.1:8188/system_stats' -TimeoutSec 8
    Line $true 'comfyui:8188' "v$($st.system.comfyui_version) torch $($st.system.pytorch_version)"
} catch { Line $false 'comfyui:8188' 'not running' }

# 4. audio/LLM side services (informational only)
foreach ($port in 11434) {
    $up = Test-NetConnection -ComputerName 127.0.0.1 -Port $port -InformationLevel Quiet -WarningAction SilentlyContinue
    Line $up "service:$port" $(if ($up) { 'listening' } else { 'not listening' })
}

# 5. disk headroom (C: is the fragile one)
foreach ($d in 'C','D') {
    $drv = Get-PSDrive -Name $d -ErrorAction SilentlyContinue
    if ($drv) {
        $freeGb = [math]::Round($drv.Free / 1GB, 1)
        Line ($freeGb -gt 5) "disk:$d" "$freeGb GB free"
    }
}

# 6. locks and queue
$lk = Get-ChildItem (Join-Path $root 'locks') -Filter *.lock -ErrorAction SilentlyContinue
Line $true 'locks' "$($lk.Count) active"
foreach ($f in $lk) {
    try { $j = Get-Content $f.FullName -Raw | ConvertFrom-Json
          "        held: $($j.resource) by $($j.agent) until $($j.expires_at)" } catch { }
}
$inbox = (Get-ChildItem (Join-Path $root 'handoff\inbox') -Filter *.json -ErrorAction SilentlyContinue).Count
$claimed = (Get-ChildItem (Join-Path $root 'handoff\claimed') -Filter *.json -ErrorAction SilentlyContinue).Count
Line $true 'handoff' "inbox=$inbox claimed=$claimed"

# 7. deep: real MCP handshakes
if ($Deep) {
    $probe = Join-Path $root 'scripts\mcp_probe.py'
    $cfg = Join-Path $env:USERPROFILE '.mcp.json'
    if (Test-Path $cfg) {
        $m = Get-Content $cfg -Raw | ConvertFrom-Json
        foreach ($k in 'playwright','ai-studio-fs','comfyui') {
            $s = $m.mcpServers.$k
            if (-not $s) { Line $false "mcp:$k" 'not configured'; continue }
            $a = @($probe, '--cmd', $s.command, '--timeout', '45', '--json', (Join-Path $root "logs\doctor-$k.json"))
            foreach ($x in $s.args) { $a += '--arg'; $a += $x }
            if ($s.env) { foreach ($p in $s.env.PSObject.Properties) { $a += '--env'; $a += "$($p.Name)=$($p.Value)" } }
            & py -3.12 @a *> $null
            $code = $LASTEXITCODE
            $j = Get-Content (Join-Path $root "logs\doctor-$k.json") -Raw -ErrorAction SilentlyContinue | ConvertFrom-Json
            Line ($code -eq 0) "mcp:$k" "handshake=$($j.handshake_ok) tools=$($j.tool_count) proto=$($j.protocol_version)"
        }
    }
}

""
if ($fail -eq 0) { "RESULT: healthy"; exit 0 } else { "RESULT: $fail check(s) failed"; exit 1 }
