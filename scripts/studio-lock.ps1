#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Acquire / renew / release / inspect a shared-workstation resource lock.
.DESCRIPTION
  Locks are TTL leases. A lock is NOT released when the acquiring process exits,
  because agents are long-lived sessions that may launch many short-lived
  processes. Long jobs must set -TtlMinutes large enough or call -Action renew.
.EXAMPLE
  pwsh studio-lock.ps1 -Resource gpu -Agent doubao -Action acquire -TtlMinutes 240 -Purpose "batch render"
  pwsh studio-lock.ps1 -Resource gpu -Agent doubao -Action renew -TtlMinutes 60
  pwsh studio-lock.ps1 -Resource gpu -Agent doubao -Action release
  pwsh studio-lock.ps1 -Resource gpu -Action list
#>
param(
    [Parameter(Mandatory)][string]$Resource,
    [string]$Agent = 'unknown',
    [ValidateSet('acquire', 'renew', 'release', 'list', 'status', 'force-release')][string]$Action = 'status',
    [int]$TtlMinutes = 60,
    [string]$Purpose = ''
)
Import-Module (Join-Path $PSScriptRoot 'studio.psm1') -Force

switch ($Action) {
    'acquire' {
        $r = Get-StudioLock -Resource $Resource -Agent $Agent -Purpose $Purpose -TtlMinutes $TtlMinutes
        if ($r.Acquired) {
            Write-StudioLog -Agent $Agent -Action 'lock.acquire' -Target $Resource -Detail $Purpose -Level ok
            "LOCK ACQUIRED: $Resource by $Agent (ttl ${TtlMinutes}m)"; exit 0
        }
        Write-StudioLog -Agent $Agent -Action 'lock.busy' -Target $Resource -Detail $r.Holder -Level warn
        "LOCK BUSY: $Resource held by $($r.Holder)"; exit 2
    }
    'renew' {
        try {
            if (Update-StudioLock -Resource $Resource -Agent $Agent -TtlMinutes $TtlMinutes) {
                "LOCK RENEWED: $Resource by $Agent (ttl ${TtlMinutes}m)"; exit 0
            }
            "NO LOCK TO RENEW: $Resource"; exit 1
        } catch { "$($_.Exception.Message)"; exit 2 }
    }
    'release' {
        try {
            Remove-StudioLock -Resource $Resource -Agent $Agent
        } catch {
            "LOCK REFUSED: $($_.Exception.Message)"; exit 2
        }
        Write-StudioLog -Agent $Agent -Action 'lock.release' -Target $Resource -Level info
        "LOCK RELEASED: $Resource"; exit 0
    }
    'force-release' {
        Remove-StudioLock -Resource $Resource -Force
        Write-StudioLog -Agent $Agent -Action 'lock.force-release' -Target $Resource -Level warn
        "LOCK FORCE-RELEASED: $Resource (by $Agent)"; exit 0
    }
    'list' {
        $dir = Join-Path (Get-StudioRoot) 'locks'
        $lockFiles = Get-ChildItem $dir -Filter *.lock -ErrorAction SilentlyContinue
        if (-not $lockFiles) { 'No active locks.'; exit 0 }
        $rows = foreach ($f in $lockFiles) {
            try { $j = Get-Content -LiteralPath $f.FullName -Raw | ConvertFrom-Json
                  [pscustomobject]@{ Resource = $j.resource; Agent = $j.agent; Session = $j.session
                                     Expires = $j.expires_at; Purpose = $j.purpose } } catch { }
        }
        $rows | Format-Table -AutoSize | Out-String -Width 170
    }
    'status' {
        $p = Get-LockPath -Resource $Resource
        if (Test-Path -LiteralPath $p) { Get-Content -LiteralPath $p -Raw } else { "FREE: $Resource" }
    }
}
