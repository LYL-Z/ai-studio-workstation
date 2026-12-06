#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Adopt skills that live only inside one agent's directory into the shared
  canonical store, then link them into every other agent.
.DESCRIPTION
  Canonical store  : C:\Users\Lenovo\.agents\skills   (the skills CLI's global store)
  Agent skill dirs : ~/.claude/skills, ~/.grok/skills, ~/.codex/skills,
                     ~/.workbuddy/skills, ~/.doubao/skills

  Agents whose directory already holds a real copy are left alone. Agents that
  do not support the skills CLI are linked with a directory junction, which
  needs no administrator rights and stays transparent to any directory scan.
.EXAMPLE
  pwsh adopt-skill.ps1 -Match 'cinematic|storyboard|video-' -WhatIf
  pwsh adopt-skill.ps1 -Name cinematic-shot-direction
  pwsh adopt-skill.ps1 -ListOnly
#>
param(
    [string[]]$Name,
    [string]$Match,
    [switch]$ListOnly,
    [switch]$WhatIf,
    [string]$Source = 'C:\Users\Lenovo\.codex\skills'
)
$ErrorActionPreference = 'Stop'
$Store = 'C:\Users\Lenovo\.agents\skills'
$Agents = [ordered]@{
    'claude'    = 'C:\Users\Lenovo\.claude\skills'
    'grok'      = 'C:\Users\Lenovo\.grok\skills'
    'codex'     = 'C:\Users\Lenovo\.codex\skills'
    'workbuddy' = 'C:\Users\Lenovo\.workbuddy\skills'
    'doubao'    = 'C:\Users\Lenovo\.doubao\skills'
}

if (-not (Test-Path $Store)) { throw "Canonical store missing: $Store" }

# 1. candidate = real skill directories inside the source agent dir
$candidates = Get-ChildItem $Source -Directory -Force -ErrorAction SilentlyContinue |
    Where-Object { -not $_.LinkType } |                       # skip junctions/symlinks
    Where-Object { -not $_.Name.StartsWith('.') } |
    Where-Object { Test-Path (Join-Path $_.FullName 'SKILL.md') }

if ($Match) { $candidates = $candidates | Where-Object { $_.Name -match $Match } }
if ($Name)  { $candidates = $candidates | Where-Object { $Name -contains $_.Name } }

if ($ListOnly) {
    "Candidates in ${Source}: $($candidates.Count)"
    $candidates | Select-Object Name | Format-Table -AutoSize | Out-String -Width 60
    return
}

$report = @()
foreach ($c in $candidates) {
    $dest = Join-Path $Store $c.Name
    if (Test-Path $dest) { $report += [pscustomobject]@{ Skill = $c.Name; Store = 'already'; Linked = 0 }; continue }

    if ($WhatIf) { $report += [pscustomobject]@{ Skill = $c.Name; Store = 'would-copy'; Linked = 0 }; continue }

    Copy-Item -LiteralPath $c.FullName -Destination $dest -Recurse -Force

    $linked = 0
    foreach ($a in $Agents.Keys) {
        $dir = $Agents[$a]
        if (-not (Test-Path $dir)) { continue }
        $link = Join-Path $dir $c.Name
        if (Test-Path $link) { continue }
        # If the owning agent already has the real folder, leave it in place.
        if ($a -eq 'codex') { continue }
        New-Item -ItemType Junction -Path $link -Target $dest -ErrorAction SilentlyContinue | Out-Null
        if (Test-Path $link) { $linked++ }
    }
    $report += [pscustomobject]@{ Skill = $c.Name; Store = 'copied'; Linked = $linked }
}

$report | Format-Table -AutoSize | Out-String -Width 80
"Store now holds: $((Get-ChildItem $Store -Directory).Count) skills"
