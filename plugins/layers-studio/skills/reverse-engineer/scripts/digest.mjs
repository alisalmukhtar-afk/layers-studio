// One compact digest of every analyzed video: stats, spoken words, cleaned on-screen text.
import { readdirSync, readFileSync, existsSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';
const ROOT = process.env.RE_ROOT || process.cwd(); // research folder: set RE_ROOT or run from it
const rows = [];
for (const id of readdirSync(ROOT)) {
  const f = join(ROOT, id, 'result.json'); if (!existsSync(f)) continue;
  const o = JSON.parse(readFileSync(f, 'utf8')), m = o.metadata || {};
  const whisper = (o.warnings || []).some(w => /Whisper fallback/.test(w));
  const said = (o.transcript || []).map(t => t.text).join(' ').replace(/\s+/g, ' ').trim();
  // keep OCR lines that look like real words (drop the noisy fragments OCR finds in pixel art)
  const ocr = [...new Set((o.ocrResults || []).flatMap(r => r.text.split(/\n+/))
    .map(s => s.replace(/[^A-Za-z0-9$%.,:?!'#/ ()+-]/g, ' ').replace(/\s+/g, ' ').trim())
    .filter(s => s.length >= 8 && (s.match(/[A-Za-z]{3,}/g) || []).length >= 2))].slice(0, 25);
  rows.push({ id, title: m.title, views: m.viewCount ?? m.views, dur: m.duration, date: m.uploadDate || m.upload_date, likes: m.likeCount,
    said: whisper && /flower|thank you\.?$/i.test(said) ? '(music only; Whisper output discarded)' : said + (whisper ? ' [whisper]' : ''), ocr });
}
rows.sort((a, b) => String(a.date).localeCompare(String(b.date)));
const out = rows.map(r => `### ${r.title}\nid ${r.id} | ${r.dur}s | views ${r.views} | likes ${r.likes ?? '?'} | ${r.date}\nSAID: ${r.said || '(none)'}\nON SCREEN: ${r.ocr.join(' / ')}\n`).join('\n');
writeFileSync(join(ROOT, 'digest.md'), out);
console.log(out);

