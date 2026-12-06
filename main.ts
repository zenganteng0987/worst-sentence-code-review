import { mkdirSync, writeFileSync } from "node:fs";
import { dirname } from "node:path";

const OUTPUT_PATH = "/output/entry.txt";

const ENTRY =
  "Your function takes 14 parameters, three of them are booleans called flag1, flag2 and flag3, and I still have no idea what it does.";

function writeEntry(text: string): void {
  mkdirSync(dirname(OUTPUT_PATH), { recursive: true });
  writeFileSync(OUTPUT_PATH, text + "\n", "utf8");
}

writeEntry(ENTRY);
