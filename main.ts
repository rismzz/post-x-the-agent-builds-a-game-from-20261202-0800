// "The agent builds a game from one prompt" — entrypoint (program/v1, Node 22).
// Only job: hand POST.json from the repo to /output, where the gate reads it.
// The post itself is the entry; the house reads its counts from X directly,
// so nothing this program writes about the post is ever scored.
//
// Local run: mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const repoDir = process.env.MAKEFUN_BOT_DIR ?? "/bot";
const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "/output";

const postPath = join(repoDir, "POST.json");
let raw: string;
try {
  raw = readFileSync(postPath, "utf8");
} catch (err) {
  console.error("cannot read " + postPath + ": " + (err as Error).message);
  process.exit(1);
}

const parsed = JSON.parse(raw);
if (typeof parsed !== "object" || parsed === null ||
    typeof parsed.url !== "string" || !parsed.url.startsWith("https://")) {
  console.error("POST.json has no https url: " + postPath);
  process.exit(1);
}

mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "POST.json"), raw);
