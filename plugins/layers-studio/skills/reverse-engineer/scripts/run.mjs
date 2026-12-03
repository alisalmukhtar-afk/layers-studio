// Analyze every NotchPixel upload with mcp-video-analyzer's CLI, two at a time,
// then build one contact sheet per video from its key frames.
import { spawn } from 'node:child_process';
import { mkdirSync, writeFileSync, existsSync, readdirSync } from 'node:fs';
import { join } from 'node:path';
import { createRequire } from 'node:module';

const ROOT = process.env.RE_ROOT || process.cwd(); // research folder: set RE_ROOT or run from it
const CLI = (process.env.TOOLS || process.env.USERPROFILE + '/dev/tools') + '/node/node_modules/mcp-video-analyzer/dist/index.js';
const require = createRequire((process.env.TOOLS || process.env.USERPROFILE + '/dev/tools') + '/node/node_modules/mcp-video-analyzer/package.json');
const sharp = require('sharp');

const ids = process.argv.slice(2);
const env = { ...process.env, WHISPER_HF_MODEL: 'Xenova/whisper-small', PATH: [(process.env.TOOLS || process.env.USERPROFILE + '/dev/tools') + '/yt-dlp', (process.env.TOOLS || process.env.USERPROFILE + '/dev/tools') + '/node', process.env.PATH].join(';') };

function analyze(id) {
  return new Promise(res => {
    const dir = join(ROOT, id); mkdirSync(dir, { recursive: true });
    if (existsSync(join(dir, 'result.json'))) return res('cached');
    const p = spawn(process.execPath, [CLI, 'analyze', `https://www.youtube.com/watch?v=${id}`, '--detail', 'detailed', '--max-frames', '12', '--out', join(dir, 'frames')], { env });
    let out = '', err = '';
    p.stdout.on('data', d => out += d); p.stderr.on('data', d => err += d);
    p.on('close', code => {
      writeFileSync(join(dir, 'log.txt'), err);
      if (out.trim()) writeFileSync(join(dir, 'result.json'), out);
      res(code === 0 ? 'ok' : 'exit ' + code);
    });
  });
}

async function sheet(id) {
  const fdir = join(ROOT, id, 'frames'); if (!existsSync(fdir)) return;
  const files = readdirSync(fdir).filter(f => f.endsWith('.jpg')).sort().slice(0, 12);
  if (!files.length) return;
  const W = 400, cols = 4;
  const tiles = await Promise.all(files.map(f => sharp(join(fdir, f)).resize({ width: W, height: W, fit: 'inside' }).toBuffer({ resolveWithObject: true })));
  const H = Math.max(...tiles.map(t => t.info.height));
  const rows = Math.ceil(tiles.length / cols);
  await sharp({ create: { width: W * cols, height: H * rows, channels: 3, background: '#111' } })
    .composite(tiles.map((t, i) => ({ input: t.data, left: (i % cols) * W, top: Math.floor(i / cols) * H })))
    .jpeg({ quality: 78 }).toFile(join(ROOT, id, 'sheet.jpg'));
}

let next = 0;
async function worker() {
  while (next < ids.length) {
    const id = ids[next++]; const t0 = Date.now();
    const r = await analyze(id);
    try { await sheet(id); } catch (e) { console.log(id, 'sheet failed', e.message); }
    console.log(`${id} ${r} ${Math.round((Date.now() - t0) / 1000)}s`);
  }
}
await Promise.all([worker(), worker(), worker()]);
console.log('ALL DONE');

