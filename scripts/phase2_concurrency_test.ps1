$ErrorActionPreference = "Stop"
$lock = "D:\AI-Studio\scripts\studio-lock.ps1"
$claim = "D:\AI-Studio\scripts\claim.py"
$python = "C:\Users\Lenovo\AppData\Local\Programs\Python\Python312\python.exe"
$results = @()
New-Item -ItemType Directory -Force -Path "D:\AI-Studio\locks" | Out-Null
Remove-Item "D:\AI-Studio\locks\phase2-race.lock" -ErrorAction SilentlyContinue
Remove-Item "D:\AI-Studio\locks\phase2-expired.lock" -ErrorAction SilentlyContinue

function Invoke-Lock {
    param([string]$Agent, [string]$Action, [int]$Ttl = 30, [string]$Resource = "phase2-race")
    $p = Start-Process -FilePath "powershell" -WindowStyle Hidden -PassThru -ArgumentList @(
        "-NoProfile", "-File", $lock,
        "-Resource", $Resource, "-Agent", $Agent, "-Action", $Action,
        "-TtlMinutes", "$Ttl", "-Purpose", "phase2-test"
    )
    $p.WaitForExit()
    return $p.ExitCode
}

function Add-Result($name, $ok, $detail) {
    $script:results += [pscustomobject]@{ test = $name; pass = [bool]$ok; detail = $detail }
}

# Dual-process race. The lock file is the mutex, so exactly one acquire wins.
$a = Start-Process -FilePath "powershell" -WindowStyle Hidden -PassThru -ArgumentList @(
    "-NoProfile", "-File", $lock, "-Resource", "phase2-race", "-Agent", "racer-a",
    "-Action", "acquire", "-TtlMinutes", "30", "-Purpose", "race"
)
$b = Start-Process -FilePath "powershell" -WindowStyle Hidden -PassThru -ArgumentList @(
    "-NoProfile", "-File", $lock, "-Resource", "phase2-race", "-Agent", "racer-b",
    "-Action", "acquire", "-TtlMinutes", "30", "-Purpose", "race"
)
$a.WaitForExit(); $b.WaitForExit()
$codes = @($a.ExitCode, $b.ExitCode) | Sort-Object
Add-Result "dual-process-race" (($codes -join ",") -eq "0,2") ("exit=" + ($codes -join ","))

$holder = if ($a.ExitCode -eq 0) { "racer-a" } else { "racer-b" }
$other = if ($holder -eq "racer-a") { "racer-b" } else { "racer-a" }

# The acquiring process has already exited. The lease must still be busy.
$afterExit = Invoke-Lock -Agent "racer-c" -Action "acquire"
Add-Result "process-exit-keeps-lease" ($afterExit -eq 2) "third_exit=$afterExit"

$refused = Invoke-Lock -Agent $other -Action "release"
Add-Result "non-holder-release-refused" ($refused -eq 2) "exit=$refused"

$renewOther = Invoke-Lock -Agent $other -Action "renew"
Add-Result "non-holder-renew-refused" ($renewOther -eq 2) "exit=$renewOther"

$renewHolder = Invoke-Lock -Agent $holder -Action "renew"
Add-Result "holder-renew" ($renewHolder -eq 0) "exit=$renewHolder"

$released = Invoke-Lock -Agent $holder -Action "release"
Add-Result "holder-release" ($released -eq 0) "exit=$released"

# Expired lease can be taken, and the old holder can no longer renew it.
$expired = @{
    resource = "phase2-expired"
    agent = "old-holder"
    session = "old-holder"
    pid = 1
    acquired_at = "2020-01-01T00:00:00Z"
    expires_at = "2020-01-01T00:01:00Z"
    purpose = "expired"
    renewals = 0
} | ConvertTo-Json -Compress
New-Item -ItemType Directory -Force -Path "D:\AI-Studio\locks" | Out-Null
Set-Content -LiteralPath "D:\AI-Studio\locks\phase2-expired.lock" -Value $expired -Encoding utf8
$took = Invoke-Lock -Agent "new-holder" -Action "acquire" -Resource "phase2-expired" -Ttl 5
$oldRenew = Invoke-Lock -Agent "old-holder" -Action "renew" -Resource "phase2-expired"
Add-Result "expired-lease-reclaimed" ($took -eq 0 -and $oldRenew -eq 2) "take=$took old_renew=$oldRenew"
Invoke-Lock -Agent "new-holder" -Action "release" -Resource "phase2-expired" | Out-Null

# Claim mutex: two processes, one task.
$task = "phase2-claim-race"
Remove-Item "D:\AI-Studio\.claims\$task.json" -ErrorAction SilentlyContinue
$c1 = Start-Process -FilePath $python -WindowStyle Hidden -PassThru -ArgumentList @($claim, "claim", $task, "agent-a", "1", "reports")
$c2 = Start-Process -FilePath $python -WindowStyle Hidden -PassThru -ArgumentList @($claim, "claim", $task, "agent-b", "1", "reports")
$c1.WaitForExit(); $c2.WaitForExit()
$claimCodes = @($c1.ExitCode, $c2.ExitCode) | Sort-Object
Add-Result "claim-dual-process" (($claimCodes -join ",") -eq "0,1") ("exit=" + ($claimCodes -join ","))
& $python $claim release $task $(if ($c1.ExitCode -eq 0) { "agent-a" } else { "agent-b" }) | Out-Null

$out = "D:\AI-Studio\reports\concurrency-test-raw.json"
$results | ConvertTo-Json | Set-Content -LiteralPath $out -Encoding utf8
$results | Format-Table -AutoSize | Out-String
if ($results.pass -contains $false) { exit 1 }
exit 0
