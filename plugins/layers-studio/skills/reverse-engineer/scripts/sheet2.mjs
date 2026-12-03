// node sheet2.mjs <framesDir> <out.jpg> <from> <to> [step] [cropLeft cropTop cropW cropH] [tileW] [cols]
import { createRequire } from 'node:module';
import { readdirSync } from 'node:fs';
import { join } from 'node:path';
const require = createRequire((process.env.TOOLS || process.env.USERPROFILE + '/dev/tools') + '/node/node_modules/mcp-video-analyzer/package.json');
const sharp = require('sharp');
const [dir, out, from, to, step = 1, cl, ct, cw, ch, tw = 760, cols = 2] = process.argv.slice(2);
const files = readdirSync(dir).filter(f => f.endsWith('.jpg')).sort();
const pick = [];
for (let i = +from; i <= +to; i += +step) if (files[i - 1]) pick.push(files[i - 1]);
const tiles = await Promise.all(pick.map(async f => {
  let s = sharp(join(dir, f));
  if (cw) s = s.extract({ left: +cl, top: +ct, width: +cw, height: +ch });
  const b = await s.resize({ width: +tw }).toBuffer({ resolveWithObject: true });
  // stamp the second number
  const label = Buffer.from(`<svg width="60" height="22"><rect width="60" height="22" fill="#000"/><text x="4" y="16" fill="#ff0" font-size="15" font-family="Arial">${parseInt(f)}s</text></svg>`);
  const data = await sharp(b.data).composite([{ input: label, left: 0, top: 0 }]).toBuffer();
  return { data, info: b.info };
}));
const W = +tw, H = Math.max(...tiles.map(t => t.info.height)), C = +cols, R = Math.ceil(tiles.length / C);
await sharp({ create: { width: W * C + (C - 1) * 4, height: H * R + (R - 1) * 4, channels: 3, background: '#f0f' } })
  .composite(tiles.map((t, i) => ({ input: t.data, left: (i % C) * (W + 4), top: Math.floor(i / C) * (H + 4) })))
  .jpeg({ quality: 85 }).toFile(out);
console.log(out, pick.length, 'tiles');
