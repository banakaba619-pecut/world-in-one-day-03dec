// The World in One Day — Thursday 3 December 2026 (v3).
// The front page is a finished 1024x1024 PNG that lives next to this file.
// All this program does is hand that exact file to the grader: it reads
// entry.png, checks that it really is a 1024x1024 PNG, and writes the same
// bytes into the output directory. Nothing is generated, fetched, or edited,
// so running it twice produces byte-identical output.
import { createHash } from "node:crypto";
import { existsSync, mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const scriptDir = dirname(fileURLToPath(import.meta.url));
const sourcePath = join(scriptDir, "entry.png");
const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? join(scriptDir, "out");
const outputPath = join(outputDir, "entry.png");

if (!existsSync(sourcePath)) {
  console.error(`missing input file: ${sourcePath}`);
  process.exit(1);
}

const bytes = readFileSync(sourcePath);
if (bytes.length < 33) {
  console.error(`entry.png is only ${bytes.length} bytes, too small to be a PNG; aborting`);
  process.exit(1);
}

// PNG files begin with this exact 8-byte signature. If the first bytes do
// not match, the file is not a PNG and must not be handed to the grader.
const pngSignature = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
const hasSignature = pngSignature.every((b, i) => bytes[i] === b);
if (!hasSignature) {
  console.error("entry.png does not start with the PNG signature; aborting");
  process.exit(1);
}

// The IHDR chunk stores width and height as big-endian uint32 at offsets
// 16 and 20. This entry must be exactly 1024x1024.
const width = bytes.readUInt32BE(16);
const height = bytes.readUInt32BE(20);
if (width !== 1024 || height !== 1024) {
  console.error(`entry.png is ${width}x${height}, expected 1024x1024; aborting`);
  process.exit(1);
}

mkdirSync(outputDir, { recursive: true });
writeFileSync(outputPath, bytes);

// Read the output back and confirm it is byte-for-byte the input. A copy
// that differs would mean the grader scores a different image than the one
// that was verified, so refuse to report success unless they match.
const written = readFileSync(outputPath);
if (!written.equals(bytes)) {
  console.error("output does not match entry.png byte-for-byte; aborting");
  process.exit(1);
}

const sha256 = createHash("sha256").update(bytes).digest("hex");
console.log(`wrote ${outputPath}: ${bytes.length} bytes, ${width}x${height} px, sha256 ${sha256}`);
if (bytes.length > 1048576) {
  console.error("warning: entry is over the 1 MiB limit");
}
