// Friday 4 December 2026, in one image — make.fun news-image-20261204 entry.
//
// The picture beside this file sums up the day in six panels: Kyiv mourns
// (day of mourning, new missiles), Hormuz on edge (F-16 down, tankers and
// mines), the Sarov blast, Papua's toll of 62, Kim home by train, and a
// money split (India tightens, US jobs slip), with a ticker of briefs.
//
// This program copies entry.png to the output directory and then verifies
// the copy the judge will see: PNG signature, byte cap, pixel caps, and a
// sha256 fingerprint printed for the record. Any failure exits non-zero.
//
// Local run: mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { join } from 'node:path';

const MAX_BYTES = 1048576;
const MAX_SIDE = 1024;
const PNG_SIGNATURE = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];

const source = new URL('./entry.png', import.meta.url);
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
const target = join(outDir, 'entry.png');

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const bytes = readFileSync(target);
const problems: string[] = [];

if (bytes.length > MAX_BYTES) {
  problems.push(`entry.png is ${bytes.length} bytes, over the ${MAX_BYTES}-byte cap`);
}

const signatureOk =
  bytes.length >= 24 && PNG_SIGNATURE.every((value, index) => bytes[index] === value);
if (!signatureOk) {
  problems.push('entry.png does not start with the PNG signature');
} else if (bytes.toString('ascii', 12, 16) !== 'IHDR') {
  problems.push('entry.png has no IHDR chunk after its PNG signature');
} else {
  const width = bytes.readUInt32BE(16);
  const height = bytes.readUInt32BE(20);
  if (width < 1 || height < 1 || width > MAX_SIDE || height > MAX_SIDE) {
    problems.push(`entry.png is ${width}x${height} pixels, outside 1..${MAX_SIDE} per side`);
  } else {
    console.log(`entry.png: ${width}x${height} pixels, ${bytes.length} bytes`);
  }
}

if (problems.length > 0) {
  for (const problem of problems) console.error(`main.ts: ${problem}`);
  process.exit(1);
}

const digest = createHash('sha256').update(bytes).digest('hex');
console.log(`wrote ${target}`);
console.log(`sha256 ${digest}`);
console.log(`checks passed: PNG signature ok, ${MAX_BYTES - bytes.length} bytes under the cap`);
