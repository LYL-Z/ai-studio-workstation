#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Filesystem-based task handoff queue shared by all agents on the workstation.
.DESCRIPTION
  Task cards are JSON files. Claiming is an atomic move into claimed/, so two
  agents can never both take the same card.
.EXAMPLE
  pwsh studio-task.ps1 -Action submit  -Title "Render teaser A" -Agent doubao -To grok -Acceptance "1080p24, QC pass"
  pwsh studio-task.ps1 -Action claim   -Agent grok
  pwsh studio-task.ps1 -Action complete -Id task-... -Agent grok -Result "D:\AI-Studio\outputs\grok\..."
  pwsh studio-task.ps1 -Action list
#>
param(
    [Parameter(Mandatory)][ValidateSet('submit', 'claim', 'complete', 'fail', 'list', 'show')][string]$Action,
    [string]$Title = '',
    [string]$Agent = 'unknown',
    [string]$To = 'any',
    [string]$Acceptance = '',
    [string]$Inputs = '',
    [string]$OutputsDir = '',
    [ValidateSet('low', 'normal', 'high')][string]$Priority = 'normal',
    [string]$Id = '',
    [string]$Result = '',
    [string]$Reason = ''
)
Import-Module (Join-Path $PSScriptRoot 'studio.psm1') -Force
$root = Get-StudioRoot
$inbox = Join-Path $root 'handoff\inbox'
$claimed = Join-Path $root 'handoff\claimed'
$done = Join-Path $root 'handoff\done'
$archive = Join-Path $root 'handoff\archive'

switch ($Action) {
    'submit' {
        if (-not $Title) { throw 'Title is required for submit' }
        $taskId = New-StudioId -Prefix 'task'
        $card = [ordered]@{
            id = $taskId; title = $Title; from = $Agent; to = $To; priority = $Priority
            state = 'inbox'; created_at = (Get-StudioUtcNow)
            acceptance = $Acceptance; inputs = $Inputs
            outputs_dir = $(if ($OutputsDir) { $OutputsDir } else { Join-Path $root "outputs\$Agent" })
            claimed_by = $null; claimed_at = $null; completed_at = $null; result = $null; reason = $null
        } | ConvertTo-Json -Depth 5
        $file = Join-Path $inbox "$taskId.json"
        Set-Content -LiteralPath $file -Value $card -Encoding utf8
        Write-StudioLog -Agent $Agent -Action 'task.submit' -Target $taskId -Detail $Title -Level ok
        "SUBMITTED $taskId -> $file"
    }
    'claim' {
        $candidates = Get-ChildItem $inbox -Filter *.json -ErrorAction SilentlyContinue |
            Sort-Object LastWriteTime
        $taken = $null
        foreach ($c in $candidates) {
            try { $j = Get-Content -LiteralPath $c.FullName -Raw | ConvertFrom-Json } catch { continue }
            if ($j.to -ne 'any' -and $j.to -ne $Agent) { continue }
            $target = Join-Path $claimed $c.Name
            try {
                Move-Item -LiteralPath $c.FullName -Destination $target -ErrorAction Stop
                $j.state = 'claimed'; $j.claimed_by = $Agent; $j.claimed_at = (Get-StudioUtcNow)
                Set-Content -LiteralPath $target -Value ($j | ConvertTo-Json -Depth 5) -Encoding utf8
                $taken = $j
                break
            } catch { continue }   # lost the race to another agent, try next
        }
        if ($taken) {
            Write-StudioLog -Agent $Agent -Action 'task.claim' -Target $taken.id -Detail $taken.title -Level ok
            "CLAIMED $($taken.id): $($taken.title)"
        } else { 'NOTHING TO CLAIM'; exit 1 }
    }
    'complete' {
        if (-not $Id) { throw 'Id is required' }
        $src = Join-Path $claimed "$Id.json"
        if (-not (Test-Path $src)) { throw "Task $Id is not claimed" }
        $j = Get-Content -LiteralPath $src -Raw | ConvertFrom-Json
        $j.state = 'done'; $j.completed_at = (Get-StudioUtcNow); $j.result = $Result
        $dst = Join-Path $done "$Id.json"
        Set-Content -LiteralPath $dst -Value ($j | ConvertTo-Json -Depth 5) -Encoding utf8
        Remove-Item -LiteralPath $src -Force
        Write-StudioLog -Agent $Agent -Action 'task.complete' -Target $Id -Detail $Result -Level ok
        "DONE $Id"
    }
    'fail' {
        if (-not $Id) { throw 'Id is required' }
        $src = Join-Path $claimed "$Id.json"
        if (-not (Test-Path $src)) { throw "Task $Id is not claimed" }
        $j = Get-Content -LiteralPath $src -Raw | ConvertFrom-Json
        $j.state = 'failed'; $j.reason = $Reason; $j.completed_at = (Get-StudioUtcNow)
        Set-Content -LiteralPath (Join-Path $done "$Id.json") -Value ($j | ConvertTo-Json -Depth 5) -Encoding utf8
        Remove-Item -LiteralPath $src -Force
        Write-StudioLog -Agent $Agent -Action 'task.fail' -Target $Id -Detail $Reason -Level fail
        "FAILED $Id -> $Reason"
    }
    'list' {
        '--- INBOX ---'
        Get-ChildItem $inbox -Filter *.json -ErrorAction SilentlyContinue |
            ForEach-Object { try { $j = Get-Content $_.FullName -Raw | ConvertFrom-Json
                '{0}  {1,-18} {2,-8} {3}' -f $j.id, $j.to, $j.priority, $j.title } catch { } }
        '--- CLAIMED ---'
        Get-ChildItem $claimed -Filter *.json -ErrorAction SilentlyContinue |
            ForEach-Object { try { $j = Get-Content $_.FullName -Raw | ConvertFrom-Json
                '{0}  by {1,-10} {2}' -f $j.id, $j.claimed_by, $j.title } catch { } }
        '--- DONE ---'
        Get-ChildItem $done -Filter *.json -ErrorAction SilentlyContinue |
            ForEach-Object { try { $j = Get-Content $_.FullName -Raw | ConvertFrom-Json
                '{0}  {1,-8} {2}' -f $j.id, $j.state, $j.title } catch { } }
    }
    'show' {
        $found = Get-ChildItem (Join-Path $root 'handoff') -Recurse -Filter "$Id.json" -ErrorAction SilentlyContinue |
            Select-Object -First 1
        if ($found) { Get-Content -LiteralPath $found.FullName -Raw } else { "Task $Id not found" }
    }
}
