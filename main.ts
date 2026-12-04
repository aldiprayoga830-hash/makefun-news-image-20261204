// News-image entry (Node 22, stdlib only): copies the poster drawn by
// make_image.py (entry.png, next to this file) to /output/entry.png.
// The gate takes a whole PNG or JPEG of at most 1 MiB and 1024x1024 px;
// this program copies either way, but warns on stderr when the picture
// is past a limit, so a local run shows it before you submit.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, readFileSync, statSync } from 'node:fs';
import { join } from 'node:path';

const src = new URL('./entry.png', import.meta.url);
const out = join(process.env.MAKEFUN_OUTPUT_DIR ?? '/output', 'entry.png');
copyFileSync(src, out);

// Gate limits, checked locally: bytes and PNG pixel size from the IHDR.
const buf = readFileSync(src);
const size = statSync(src).size;
const problems: string[] = [];
if (size > 1048576) problems.push(`entry.png is ${size} bytes (max 1048576)`);
const pngSig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
if (!pngSig.every((v, i) => buf[i] === v)) {
  problems.push('entry.png is not a PNG (expected PNG signature)');
} else {
  const w = buf.readUInt32BE(16);
  const h = buf.readUInt32BE(20);
  if (w > 1024 || h > 1024) problems.push(`entry.png is ${w}x${h} px (max 1024x1024)`);
}
for (const p of problems) console.error(`gate: ${p}`);
