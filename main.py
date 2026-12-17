#!/usr/bin/env python3
"""Write the entry text for the JSON Cleanup Sprint bounty.

The judged text is a Node.js 22 (stdlib-only) program that reads a
JSON array of objects from stdin, keeps the first record per id,
sorts survivors by numeric id ascending, and writes the JSON
array to stdout with all fields preserved.
"""
import os

ENTRY = """// JSON Cleanup Sprint - Node.js 22, standard library only.
// Reads a JSON array of objects from stdin, keeps the FIRST
// record per id (later duplicates dropped), sorts survivors by
// numeric id ascending (negatives numerically: -10 < -2 < 3),
// preserves every field, writes the JSON array to stdout.
// Empty array -> []. Input valid; ids are safe integers.
const fs = require("node:fs");
const records = JSON.parse(fs.readFileSync(0, "utf8"));
const firstById = new Map(); // O(n) first-wins dedupe
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}
// Records untouched: all fields survive. Explicit comparator is
// exact for safe integers (no subtraction overflow), negatives ok.
const result = [...firstById.values()].sort(
  (a, b) => (a.id < b.id ? -1 : a.id > b.id ? 1 : 0)
);
process.stdout.write(JSON.stringify(result) + "\\n");
"""


def write_entry():
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry text must be 1..1000 non-blank characters")
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(ENTRY)
            os.chmod(path, 0o644)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    write_entry()
