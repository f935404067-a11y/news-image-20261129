// News-image entry for make.fun's "Sum up 29 November's world news in one
// image" bounty (news-image-20261129).
//
// The image itself is entry.png beside this file, drawn offline by
// draw_news.py from the verified news of Sunday 29 November 2026
// (see SOURCES.md). This program only copies it to the grader's output
// directory, so both graded runs write byte-identical files.
//
// Run locally with:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
//
// Node 22, standard library only; no network, nothing installed.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const OUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const SRC = new URL("./entry.png", import.meta.url);
const DEST = join(OUT_DIR, "entry.png");

const PNG_MAGIC = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const buf = readFileSync(SRC);
const head = buf.subarray(0, 8);
if (!PNG_MAGIC.every((b, i) => head[i] === b)) {
  throw new Error("entry.png is not a PNG file");
}
// IHDR width/height are the first 8 bytes after the 8-byte signature,
// the 4-byte chunk length and the "IHDR" tag (offsets 16 and 20).
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
const bytes = statSync(SRC).size;
if (bytes > 1048576) {
  throw new Error(`entry.png is ${bytes} bytes, over the 1 MiB cap`);
}

mkdirSync(OUT_DIR, { recursive: true });
copyFileSync(SRC, DEST);
console.log(`copied entry.png (${bytes} bytes) to ${DEST}`);
