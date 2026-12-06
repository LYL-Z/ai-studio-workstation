#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Link canonical-store skills into an agent's skills directory by named profile.
.DESCRIPTION
  The `skills` CLI knows Claude Code, Codex, Grok Build, Cursor and others, but it
  does not know WorkBuddy or Doubao. This script closes that gap: it junctions
  canonical skills into any agent directory that is missing them, driven by a
  named profile so we do not dump every skill into every agent.

  Profiles live in ..\registry\skill-profiles.json
.EXAMPLE
  pwsh link-store-skills.ps1 -Profile video -Agent workbuddy -Agent doubao
  pwsh link-store-skills.ps1 -Profile video -All -DryRun
#>
param(
    [Parameter(Mandatory)][string]$Profile = 'video',
    [string[]]$Agent,
    [switch]$All,
    [switch]$DryRun,
    [switch]$Prune
)
$ErrorActionPreference = 'Stop'
$store = 'C:\Users\Lenovo\.agents\skills'
$profileFile = Join-Path (Split-Path -Parent $PSScriptRoot) 'registry\skill-profiles.json'

$agentDirs = [ordered]@{
    'claude'    = 'C:\Users\Lenovo\.claude\skills'
    'grok'      = 'C:\Users\Lenovo\.grok\skills'
    'codex'     = 'C:\Users\Lenovo\.codex\skills'
    'workbuddy' = 'C:\Users\Lenovo\.workbuddy\skills'
    'doubao'    = 'C:\Users\Lenovo\.doubao\skills'
}

if ($All) { $Agent = $agentDirs.Keys }
if (-not $Agent) { throw 'Specify -Agent or -All' }

$profiles = Get-Content $profileFile -Raw | ConvertFrom-Json
$names = $profiles.$Profile
if (-not $names) { throw "Unknown profile '$Profile' in $profileFile" }

foreach ($a in $Agent) {
    if (-not $agentDirs.Contains($a)) { "SKIP unknown agent '$a'"; continue }
    $dir = $agentDirs[$a]
    if (-not (Test-Path $dir)) { "SKIP $a (no skills dir)"; continue }

    $linked = 0; $present = 0; $missingSource = @()
    foreach ($n in $names) {
        $src = Join-Path $store $n
        if (-not (Test-Path $src)) { $missingSource += $n; continue }
        $link = Join-Path $dir $n
        if (Test-Path $link) { $present++; continue }
        if ($DryRun) { "  would link: $n"; continue }
        New-Item -ItemType Junction -Path $link -Target $src -ErrorAction SilentlyContinue | Out-Null
        if (Test-Path $link) { $linked++ }
    }
    "{0,-10} linked={1,-4} already={2,-4} source-missing={3}" -f $a, $linked, $present, $missingSource.Count
    if ($missingSource) { "  missing in store: $($missingSource -join ', ')" }
}
