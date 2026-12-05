import { copyFileSync, existsSync, readFileSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";
const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const dst = join(outDir, "entry.png");

if (!existsSync(src)) {
  throw new Error("entry.png not found next to main.ts");
}
copyFileSync(src, dst);

// Guard the gate: the copied file must be a whole PNG (magic bytes + IEND).
const bytes = readFileSync(dst);
const pngMagic = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!bytes.subarray(0, 8).equals(pngMagic)) {
  throw new Error("output is not a PNG file");
}
if (bytes.length < 12 || !bytes.subarray(bytes.length - 12).includes(Buffer.from("IEND"))) {
  throw new Error("output PNG is truncated (no IEND chunk)");
}
if (bytes.length > 1048576) {
  throw new Error(`output PNG is ${bytes.length} bytes, over the 1 MiB limit`);
}
