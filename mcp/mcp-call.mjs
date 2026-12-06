// MCP stdio tool-call verifier.
// Usage: node mcp-call.mjs <name> <executable> <calls-json> [server args...]
// calls-json: [{"tool":"...","args":{...}}, ...]
import { spawn } from 'node:child_process';
import fs from 'node:fs';

const [, , name, exe, callsJson, ...serverArgs] = process.argv;
if (!name || !exe || !callsJson) {
  console.error('usage: node mcp-call.mjs <name> <executable> <calls-json> [server args...]');
  process.exit(2);
}
const calls = JSON.parse(callsJson);
const isScript = /\.(mjs|cjs|js)$/i.test(exe);
const command = isScript ? process.execPath : exe;
const commandArgs = isScript ? [exe, ...serverArgs] : serverArgs;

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
  calls.forEach((call, index) => {
    setTimeout(() => {
      send({
        jsonrpc: '2.0',
        id: 10 + index,
        method: 'tools/call',
        params: { name: call.tool, arguments: call.args ?? {} },
      });
    }, 400 + index * 2500);
  });
}, 1200);

setTimeout(() => {
  const messages = stdout
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => {
      try { return JSON.parse(line); } catch { return { raw: line }; }
    });

  const results = calls.map((call, index) => {
    const msg = messages.find((m) => m.id === 10 + index);
    const content = msg?.result?.content;
    const text = Array.isArray(content)
      ? content.filter((c) => c.type === 'text').map((c) => c.text).join('\n')
      : null;
    return {
      tool: call.tool,
      args: call.args ?? {},
      isError: msg?.result?.isError ?? null,
      text: text ? text.slice(0, 6000) : null,
      structuredContent: msg?.result?.structuredContent ?? null,
      error: msg?.error ?? null,
    };
  });

  const report = {
    name,
    executable: exe,
    elapsedMs: Date.now() - started,
    results,
    stderr: stderr.slice(0, 2000),
  };
  fs.mkdirSync('D:/AI-Studio/logs', { recursive: true });
  fs.writeFileSync(`D:/AI-Studio/logs/mcp-call-${name}.json`, JSON.stringify(report, null, 2));
  console.log(JSON.stringify(report, null, 2));
  child.kill();
  process.exit(0);
}, 1200 + calls.length * 2500 + 5000);
