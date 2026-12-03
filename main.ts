// News-image entry (Node 22, standard library only).
//
// The front page is drawn by draw.py (PIL, no network, no photos) and
// shipped as entry.png; this program copies it to /output/entry.png,
// exactly the pattern the kit's starter documents. It also self-checks
// the gate limits (PNG, at most 1 MiB, at most 1024x1024) and reports
// any breach on stderr before exiting.
//
// Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const SRC = new URL('./entry.png', import.meta.url);
const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const MAX_BYTES = 1_048_576;
const MAX_SIDE = 1024;

function pngSize(buf: Buffer): { width: number; height: number } | null {
  const sig = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (buf.length < 24 || !sig.every((v, i) => buf[i] === v)) return null;
  if (buf.toString('ascii', 12, 16) !== 'IHDR') return null;
  return { width: buf.readUInt32BE(16), height: buf.readUInt32BE(20) };
}

const bytes = readFileSync(SRC);
const size = pngSize(bytes);
const problems: string[] = [];
if (bytes.length > MAX_BYTES) problems.push(`entry.png is ${bytes.length} bytes (max ${MAX_BYTES})`);
if (size === null) problems.push('entry.png is not a PNG');
else if (size.width > MAX_SIDE || size.height > MAX_SIDE) {
  problems.push(`entry.png is ${size.width}x${size.height} (max ${MAX_SIDE}x${MAX_SIDE})`);
}
if (problems.length > 0) {
  for (const p of problems) console.error(`main.ts: gate problem: ${p}`);
  process.exit(1);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, join(OUT_DIR, 'entry.png'));
// Verify the copy: the grader runs the program twice and requires
// byte-identical output, so confirm what landed matches the source.
const written = readFileSync(join(OUT_DIR, 'entry.png'));
if (!written.equals(bytes)) {
  console.error('main.ts: copied entry.png does not match the source');
  process.exit(1);
}
console.log(`main.ts: wrote entry.png (${bytes.length} bytes, ${size!.width}x${size!.height}) to ${OUT_DIR}`);
