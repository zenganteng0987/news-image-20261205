import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { join } from "node:path";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
mkdirSync(outDir, { recursive: true });

const src = join(import.meta.dirname, "entry.png");
const buf = readFileSync(src);
if (buf.length < 8 || buf[0] !== 0x89 || buf[1] !== 0x50 || buf[2] !== 0x4e ||
    buf[3] !== 0x47 || buf[4] !== 0x0d || buf[5] !== 0x0a || buf[6] !== 0x1a ||
    buf[7] !== 0x0a) {
  throw new Error("entry.png is not a PNG");
}
if (buf.length > 1048576) {
  throw new Error("entry.png is over the 1 MiB limit");
}
// IHDR: width and height are the first 8 bytes after the 8-byte signature
// and the 4-byte length + 4-byte "IHDR" chunk header.
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 limit`);
}
const iend = buf.lastIndexOf(Buffer.from("IEND"));
if (iend === -1 || iend + 8 !== buf.length) {
  throw new Error("entry.png is not a whole PNG (no IEND at the end)");
}
const dest = join(outDir, "entry.png");
copyFileSync(src, dest);
const copied = readFileSync(dest);
if (!copied.equals(buf) || statSync(dest).size !== buf.length) {
  throw new Error("copied entry.png differs from the source");
}
console.log(`wrote ${dest} (${buf.length} bytes)`);
