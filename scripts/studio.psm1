# AI-Studio shared workstation common library
# Used by all wrapper scripts. Requires PowerShell 7+.

$StudioRoot = Split-Path -Parent $PSScriptRoot
$env:AI_STUDIO_ROOT = $StudioRoot

function Get-StudioRoot { return $StudioRoot }

function Get-StudioUtcNow { return [DateTime]::UtcNow.ToString('yyyy-MM-ddTHH:mm:ssZ') }

function New-StudioId {
    param([string]$Prefix = 'task')
    $stamp = [DateTime]::UtcNow.ToString('yyyyMMdd-HHmmss')
    $rand  = -join ((97..122) + (48..57) | Get-Random -Count 4 | ForEach-Object { [char]$_ })
    return "$Prefix-$stamp-$rand"
}

# ---------------------------------------------------------------------------
# Locking
# ---------------------------------------------------------------------------
# A lock is a JSON file created with atomic CreateNew semantics. Two agents
# racing for the same resource cannot both win, because the filesystem only
# lets one CreateNew succeed.

function Get-LockPath {
    param([Parameter(Mandatory)][string]$Resource)
    $safe = ($Resource -replace '[^A-Za-z0-9_.-]', '_')
    return Join-Path $StudioRoot "locks\$safe.lock"
}

function Get-StudioLock {
    param(
        [Parameter(Mandatory)][string]$Resource,
        [Parameter(Mandatory)][string]$Agent,
        [string]$Purpose = '',
        [int]$TtlMinutes = 60,
        [string]$OwnerSession = '',
        [switch]$Force
    )

    $path = Get-LockPath -Resource $Resource
    $body = [ordered]@{
        resource    = $Resource
        agent       = $Agent
        session     = $(if ($OwnerSession) { $OwnerSession } else { $Agent })
        pid         = $PID
        host        = $env:COMPUTERNAME
        acquired_at = (Get-StudioUtcNow)
        expires_at  = ([DateTime]::UtcNow.AddMinutes($TtlMinutes).ToString('yyyy-MM-ddTHH:mm:ssZ'))
        purpose     = $Purpose
        renewals    = 0
    } | ConvertTo-Json -Compress

    for ($attempt = 0; $attempt -lt 50; $attempt++) {
        try {
            $fs = [System.IO.File]::Open($path, 'CreateNew', 'Write')
            try {
                $sw = New-Object System.IO.StreamWriter($fs)
                $sw.Write($body); $sw.Flush()
            } finally { $fs.Dispose() }
            return [pscustomobject]@{ Acquired = $true; Path = $path; Resource = $Resource }
        }
        catch {
            # Lock file exists. It stays busy until its TTL lease expires.
            #
            # Why we do NOT reclaim on "owner pid is dead": holding a lock is a
            # lease granted to an agent session, not to a process. The process
            # that called acquire normally exits immediately, so a dead-pid
            # heuristic hands the resource to a second agent while the first is
            # still working -- the exact race this system exists to prevent.
            # Long jobs must therefore either set a TTL >= their runtime or call
            # the 'renew' action periodically.
            $existing = $null
            try { $existing = Get-Content -LiteralPath $path -Raw -ErrorAction Stop | ConvertFrom-Json } catch { }
            $isStale = $false
            if (-not $existing) { $isStale = $true }          # unreadable/corrupt lock file
            elseif ($existing.expires_at) {
                $exp = [DateTime]::Parse($existing.expires_at, [Globalization.CultureInfo]::InvariantCulture,
                        [Globalization.DateTimeStyles]::AdjustToUniversal)
                if ([DateTime]::UtcNow -gt $exp) { $isStale = $true }
            }
            if ($Force) { $isStale = $true }

            if ($isStale) {
                try { Remove-Item -LiteralPath $path -Force -ErrorAction Stop } catch { }
                continue
            }
            $holder = if ($existing) { "{0} (session {1}, pid {2}, until {3})" -f $existing.agent, $existing.session, $existing.pid, $existing.expires_at } else { 'unknown' }
            return [pscustomobject]@{ Acquired = $false; Path = $path; Resource = $Resource; Holder = $holder }
        }
    }
    return [pscustomobject]@{ Acquired = $false; Path = $path; Resource = $Resource; Holder = 'timeout' }
}

function Update-StudioLock {
    param(
        [Parameter(Mandatory)][string]$Resource,
        [Parameter(Mandatory)][string]$Agent,
        [int]$TtlMinutes = 60
    )
    $path = Get-LockPath -Resource $Resource
    if (-not (Test-Path -LiteralPath $path)) { return $false }
    $j = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
    if ($j.agent -ne $Agent) { throw "LOCK_NOT_OWNED: '$Resource' is held by $($j.agent), not $Agent" }
    $newExpiry = [DateTime]::UtcNow.AddMinutes($TtlMinutes).ToString('yyyy-MM-ddTHH:mm:ssZ')
    Add-Member -InputObject $j -NotePropertyName expires_at -NotePropertyValue $newExpiry -Force
    Add-Member -InputObject $j -NotePropertyName renewals -NotePropertyValue ([int]$j.renewals + 1) -Force
    Add-Member -InputObject $j -NotePropertyName last_renewed_at -NotePropertyValue (Get-StudioUtcNow) -Force
    Set-Content -LiteralPath $path -Value ($j | ConvertTo-Json -Compress) -Encoding utf8
    return $true
}

function Remove-StudioLock {
    param(
        [Parameter(Mandatory)][string]$Resource,
        [string]$Agent = '',
        [switch]$Force
    )
    $path = Get-LockPath -Resource $Resource
    if (-not (Test-Path -LiteralPath $path)) { return 'absent' }
    if (-not $Force) {
        if (-not $Agent) { throw 'LOCK_AGENT_REQUIRED' }
        $existing = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
        if ($existing.agent -and $existing.agent -ne $Agent) {
            throw "LOCK_NOT_OWNED: '$Resource' is held by $($existing.agent), not $Agent"
        }
    }
    Remove-Item -LiteralPath $path -Force
    return 'removed'
}

function Test-StudioLockHeld {
    param(
        [Parameter(Mandatory)][string]$Resource,
        [Parameter(Mandatory)][string]$Agent
    )
    $path = Get-LockPath -Resource $Resource
    if (-not (Test-Path -LiteralPath $path)) { return $false }
    $existing = Get-Content -LiteralPath $path -Raw | ConvertFrom-Json
    if ($existing.agent -ne $Agent) { return $false }
    $expires = [DateTime]::Parse($existing.expires_at, [Globalization.CultureInfo]::InvariantCulture,
        [Globalization.DateTimeStyles]::AdjustToUniversal)
    return [DateTime]::UtcNow -lt $expires
}

function Invoke-WithStudioLock {
    param(
        [Parameter(Mandatory)][string]$Resource,
        [Parameter(Mandatory)][string]$Agent,
        [string]$Purpose = '',
        [int]$TtlMinutes = 60,
        [Parameter(Mandatory)][scriptblock]$Action
    )
    $lock = Get-StudioLock -Resource $Resource -Agent $Agent -Purpose $Purpose -TtlMinutes $TtlMinutes
    if (-not $lock.Acquired) {
        throw "LOCK_BUSY: '$Resource' held by $($lock.Holder)"
    }
    try { & $Action } finally { Remove-StudioLock -Resource $Resource -Agent $Agent }
}

# ---------------------------------------------------------------------------
# Verbose activity log (append-only JSONL, one file per day)
# ---------------------------------------------------------------------------
function Write-StudioLog {
    param(
        [Parameter(Mandatory)][string]$Agent,
        [Parameter(Mandatory)][string]$Action,
        [string]$Target = '',
        [string]$Detail = '',
        [ValidateSet('info', 'ok', 'warn', 'fail')][string]$Level = 'info'
    )
    $dir = Join-Path $StudioRoot 'logs'
    if (-not (Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }
    $file = Join-Path $dir ("studio-{0}.jsonl" -f [DateTime]::UtcNow.ToString('yyyyMMdd'))
    $rec = [ordered]@{
        ts = (Get-StudioUtcNow); agent = $Agent; action = $Action
        target = $Target; level = $Level; detail = $Detail; pid = $PID
    } | ConvertTo-Json -Compress
    Add-Content -LiteralPath $file -Value $rec -Encoding utf8
}

Export-ModuleMember -Function *
