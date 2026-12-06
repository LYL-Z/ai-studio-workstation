param(
    [switch]$Apply,
    [switch]$IncludeSample
)

$ErrorActionPreference = "Stop"
$targets = @(
    "D:\AI-Studio\runtimes\py312",
    "D:\AI-Studio\.cache"
)
if ($IncludeSample) {
    $targets += @(
        "D:\AI-Studio\projects\trailer-tech-sample\frames",
        "D:\AI-Studio\projects\trailer-tech-sample\deliverables"
    )
}

foreach ($target in $targets) {
    if ($Apply) {
        if (Test-Path $target) {
            Remove-Item -LiteralPath $target -Recurse -Force
            Write-Output "removed $target"
        } else {
            Write-Output "already absent $target"
        }
    } else {
        Write-Output "would remove $target"
    }
}

Write-Output "This script does not touch Ollama, Comfy, LM Studio, Blender, agent profiles, or model weights."
if (-not $Apply) {
    Write-Output "Dry run only. Re-run with -Apply to remove the runtime and caches."
}
