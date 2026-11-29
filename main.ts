// news-image-20261129 entry (Node 22, standard library only).
// The image is drawn by draw_news.py (Pillow, from the day's reported news)
// and shipped beside this file as entry.png; this program copies it to
// /output/entry.png, then checks it against the gate's limits so a local
// run shows any refusal before submission.
//
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);

const buf = readFileSync(DEST);
const PNG_SIG = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
const problems: string[] = [];
if (!buf.subarray(0, 8).equals(PNG_SIG)) {
  problems.push("entry.png is not a PNG (bad signature)");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (buf.length > 1048576) problems.push(`entry.png is ${buf.length} bytes (max 1048576)`);
if (width > 1024 || height > 1024) problems.push(`entry.png is ${width}x${height} px (max 1024x1024)`);
if (problems.length > 0) {
  for (const p of problems) console.error(`gate: ${p}`);
  process.exit(1);
}
console.log(`wrote ${DEST} (${buf.length} bytes, ${width}x${height} PNG)`);
