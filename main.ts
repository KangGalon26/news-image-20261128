// News-image entry for Saturday 28 November 2026 (Node 22, stdlib only).
// The image is drawn by draw.py and stored here as entry.png; this program
// copies that one file to the grader's output directory, unchanged.
//
// Run locally with:  mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
// The grader runs it twice with no network; both runs must write the same bytes,
// which a plain copy guarantees.

import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

// The entry must be a whole PNG: check its 8-byte signature before copying,
// so a truncated or non-PNG file fails loudly here instead of at the gate.
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!readFileSync(new URL("./entry.png", import.meta.url)).subarray(0, 8).equals(PNG_MAGIC)) {
  console.error("entry.png is not a PNG file");
  process.exit(1);
}

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const source = new URL("./entry.png", import.meta.url);
const target = join(outDir, "entry.png");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);

const info = statSync(target);
if (info.size > 1048576) {
  console.error(`entry.png is ${info.size} bytes, over the 1 MiB cap`);
  process.exit(1);
}
console.log(`wrote ${target} (${info.size} bytes)`);
