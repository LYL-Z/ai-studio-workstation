#!/usr/bin/env pwsh
<#
.SYNOPSIS
  Merge the AI-Studio MCP servers into every agent config that can host them.
.DESCRIPTION
  Idempotent and non-destructive: every target file is backed up first, existing
  servers are never overwritten, and only missing entries are added.

  Targets
    ~/.mcp.json            WorkBuddy and other clients that read the user-level list
    ~/.cursor/mcp.json     Grok Build (Cursor-based) and Cursor
    ~/.codex/config.toml   Codex CLI   [mcp_servers.*] blocks

  Doubao / Doubao Work do not expose an MCP entry point in this build. They are
  intentionally NOT written to; they use the CLI wrappers in ..\bin instead.
#>
param([switch]$WhatIf)
$ErrorActionPreference = 'Stop'
$root = 'D:\AI-Studio'
$mcpRoot = Join-Path $root 'mcp'
$backupDir = Join-Path $root 'registry\backups'
New-Item -ItemType Directory -Force -Path $backupDir | Out-Null

$node = 'C:\Program Files\nodejs\node.exe'
$comfyPy = 'D:\AI-Studio\mcp\servers\comfy\.venv\Scripts\comfy-mcp.exe'
$pwSh  = 'C:\WINDOWS\System32\WindowsPowerShell\v1.0\powershell.exe'

$servers = [ordered]@{
    'playwright' = [ordered]@{
        command = $node
        args = @('D:\AI-Studio\mcp\node_modules\@playwright\mcp\cli.js')
        env = @{ AI_STUDIO = '1' }
    }
    'ai-studio-fs' = [ordered]@{
        command = $node
        args = @('D:\AI-Studio\mcp\node_modules\@modelcontextprotocol\server-filesystem\dist\index.js',
                 'D:\AI-Studio')
        env = @{}
    }
    'comfyui' = [ordered]@{
        command = $comfyPy
        args = @()
        env = @{ COMFYUI_URL = 'http://127.0.0.1:8188' }
    }
}

function Backup($path) {
    if (-not (Test-Path $path)) { return }
    $stamp = [DateTime]::Now.ToString('yyyyMMdd-HHmmss')
    $name = ($path -replace '[\\/:]', '_') + ".$stamp.bak"
    Copy-Item -LiteralPath $path -Destination (Join-Path $backupDir $name) -Force
}

function MergeJson($path, $label) {
    $existing = @{}
    if (Test-Path $path) {
        try { $existing = Get-Content $path -Raw | ConvertFrom-Json -AsHashtable } catch { $existing = @{} }
    } else { $existing = @{} }

    if (-not $existing.ContainsKey('mcpServers')) { $existing['mcpServers'] = @{} }
    $added = @()
    foreach ($k in $servers.Keys) {
        if ($existing['mcpServers'].ContainsKey($k)) { continue }
        $existing['mcpServers'][$k] = $servers[$k]
        $added += $k
    }
    if ($added.Count -eq 0) { "$label : nothing to add"; return }
    if ($WhatIf) { "$label : would add $($added -join ', ')"; return }
    Backup $path
    $json = $existing | ConvertTo-Json -Depth 8
    Set-Content -LiteralPath $path -Value $json -Encoding utf8
    "$label : added $($added -join ', ')"
}

MergeJson (Join-Path $env:USERPROFILE '.mcp.json') 'user-level .mcp.json (WorkBuddy)'
MergeJson (Join-Path $env:USERPROFILE '.cursor\mcp.json') 'grok-build/cursor mcp.json'

# ---- Codex: TOML blocks, appended only when the table name is absent ----
$codex = Join-Path $env:USERPROFILE '.codex\config.toml'
if (Test-Path $codex) {
    $txt = Get-Content $codex -Raw
    $appended = @()
    $blocks = @()
    foreach ($k in $servers.Keys) {
        if ($txt -match "(?m)^\[mcp_servers\.$([regex]::Escape($k))\]") { continue }
        $argsToml = ($servers[$k].args | ForEach-Object { "'" + $_ + "'" }) -join ', '
        $envLines = ''
        if ($servers[$k].env -and $servers[$k].env.Count -gt 0) {
            $envLines = "`n[mcp_servers.$k.env]`n" + (($servers[$k].env.Keys | ForEach-Object {
                "$_ = '$($servers[$k].env[$_])'" }) -join "`n")
        }
        $b = "`n[mcp_servers.$k]`ncommand = '$($servers[$k].command)'" +
             $(if ($argsToml) { "`nargs = [$argsToml]" } else { '' }) + $envLines
        $blocks += $b
        $appended += $k
    }
    if ($appended.Count -eq 0) { "codex config.toml : nothing to add" }
    elseif ($WhatIf) { "codex config.toml : would add $($appended -join ', ')" }
    else {
        Backup $codex
        Add-Content -LiteralPath $codex -Value ($blocks -join "`n") -Encoding utf8
        "codex config.toml : added $($appended -join ', ')"
    }
} else { 'codex config.toml : not present, skipped' }
