// The World in One Day — Sunday, 29 November 2026 (Node 22, stdlib only).
// The front page is drawn by draw_entry.py into entry.png beside this file.
// This program checks the PNG header, then copies the image to the output
// directory as entry.png. Outside the grader, MAKEFUN_OUTPUT_DIR stands in
// for /output:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, existsSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const here = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const bytes = readFileSync(here);

const pngMagic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = pngMagic.every((v, i) => bytes[i] === v);
if (!isPng) throw new Error('entry.png is not a PNG (bad magic bytes)');
if (bytes.subarray(12, 16).toString('latin1') !== 'IHDR') {
  throw new Error('entry.png has no IHDR chunk where the header belongs');
}
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (bytes.length > 1048576) throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB cap`);
if (width > 1024 || height > 1024) throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);

mkdirSync(outDir, { recursive: true });
copyFileSync(here, join(outDir, 'entry.png'));
console.log(`copied entry.png (${bytes.length} bytes, ${width}x${height}) to ${join(outDir, 'entry.png')}`);
