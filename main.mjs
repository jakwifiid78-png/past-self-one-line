// One Line to Your Past Self Before That Trade — make.fun entry.
// Writes exactly one line (a warning to my past self, seconds before the
// worst trade I ever made) to /output/entry.txt.

import { mkdirSync, writeFileSync } from "node:fs";
import { join } from "node:path";

const LINE =
  "Stop. It's 2:47 a.m., you're three espressos deep, and that 50x long on the memecoin a Telegram admin 'found' for you is not a strategy — he dumped his whole bag six minutes ago, and you are the exit liquidity he prayed for.";

const outDir = process.env.OUTPUT_DIR || "/output";
mkdirSync(outDir, { recursive: true });
writeFileSync(join(outDir, "entry.txt"), LINE + "\n", "utf8");

console.log(`wrote ${LINE.length} chars to ${join(outDir, "entry.txt")}`);
