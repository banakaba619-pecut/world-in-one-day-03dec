// The World in One Day — Thursday 3 December 2026 (v2).
// The front page is a finished 1024x1024 PNG sitting next to this file.
// This program only copies it into the grader's output directory and
// reports its byte size and pixel dimensions, read from the PNG header.
// No network, no dependencies beyond the Node standard library.
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const input = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const output = join(outDir, "entry.png");

const data = readFileSync(input);

// A PNG always starts with these eight bytes: 89 50 4E 47 0D 0A 1A 0A.
// Anything else is not a PNG, so refuse to hand it to the grader.
const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const isPng = magic.every((byte, i) => data[i] === byte);
if (!isPng) {
  console.error("entry.png does not start with the PNG signature; aborting");
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(output, data);

// Width and height live at fixed offsets in the IHDR chunk.
const width = data.readUInt32BE(16);
const height = data.readUInt32BE(20);
console.log(`wrote ${output}: ${data.length} bytes, ${width}x${height} px`);
if (data.length > 1048576) console.error("over the 1 MiB limit");
if (width > 1024 || height > 1024) console.error("over the 1024x1024 limit");
