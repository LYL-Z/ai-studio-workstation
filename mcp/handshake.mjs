// Minimal MCP stdio handshake verifier.
// Usage: node handshake.mjs <name> <executable> [args...]
// Performs initialize -> notifications/initialized -> tools/list and writes a JSON report.
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [, , name, exe, ...args] = process.argv;
if (!name || !exe) {
  console.error('usage: node handshake.mjs <name> <executable> [args...]');
  process.exit(2);
}

const isScript = /\.(mjs|cjs|js)$/i.test(exe);
const command = isScript ? process.execPath : exe;
const commandArgs = isScript ? [exe, ...args] : args;

const child = spawn(command, commandArgs, {
  stdio: ['pipe', 'pipe', 'pipe'],
  env: process.env,
  windowsHide: true,
});

let stdout = '';
let stderr = '';
const started = Date.now();
const send = (obj) => child.stdin.write(JSON.stringify(obj) + '\n');

child.stdout.on('data', (d) => { stdout += d.toString(); });
child.stderr.on('data', (d) => { stderr += d.toString(); });

send({
  jsonrpc: '2.0',
  id: 1,
  method: 'initialize',
  params: {
    protocolVersion: '2024-11-05',
    capabilities: {},
    clientInfo: { name: 'ai-studio-doctor', version: '1.0.0' },
  },
});

setTimeout(() => {
  send({ jsonrpc: '2.0', method: 'notifications/initialized' });
  send({ jsonrpc: '2.0', id: 2, method: 'tools/list', params: {} });
}, 1500);

setTimeout(() => {
  const messages = stdout
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => {
      try { return JSON.parse(line); } catch { return { raw: line }; }
    });

  const init = messages.find((m) => m.id === 1);
  const tools = messages.find((m) => m.id === 2);
  const report = {
    name,
    executable: exe,
    args,
    elapsedMs: Date.now() - started,
    initialized: Boolean(init?.result),
    protocolVersion: init?.result?.protocolVersion ?? null,
    serverInfo: init?.result?.serverInfo ?? null,
    capabilities: init?.result?.capabilities ?? null,
    toolCount: Array.isArray(tools?.result?.tools) ? tools.result.tools.length : null,
    tools: Array.isArray(tools?.result?.tools) ? tools.result.tools.map((t) => t.name) : [],
    stderr: stderr.slice(0, 2000),
    rawMessageCount: messages.length,
  };

  fs.mkdirSync('D:/AI-Studio/logs', { recursive: true });
  fs.writeFileSync(`D:/AI-Studio/logs/mcp-${name}.json`, JSON.stringify(report, null, 2));
  console.log(JSON.stringify(report, null, 2));
  child.kill();
  process.exit(0);
}, 7000);
