// News Image 29 Nov 2026 — entrypoint.
//
// Copies the pre-rendered summary image (entry.png, drawn offline by
// build_image.py in this repository) into the output directory the
// grader provides. Node standard library only; no network, no writes
// outside the output directory.
import { copyFileSync, mkdirSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

mkdirSync(outDir, { recursive: true });
copyFileSync(join(here, "entry.png"), join(outDir, "entry.png"));
