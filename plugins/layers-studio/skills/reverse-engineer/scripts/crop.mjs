// node crop.mjs <in> <out> <left> <top> <width> <height> [resizeWidth]
import { createRequire } from 'node:module';
const require = createRequire((process.env.TOOLS || process.env.USERPROFILE + '/dev/tools') + '/node/node_modules/mcp-video-analyzer/package.json');
const sharp = require('sharp');
const [i, o, l, t, w, h, rw] = process.argv.slice(2);
let s = sharp(i);
if (l !== undefined && w) s = s.extract({ left: +l, top: +t, width: +w, height: +h });
if (rw) s = s.resize({ width: +rw });
await s.png().toFile(o);
const m = await sharp(o).metadata(); console.log(o, m.width + 'x' + m.height);
