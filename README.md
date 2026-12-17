# JSON Cleanup Sprint — First-Wins Dedupe, Numeric Sort

[![make.fun · u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/cendelobening/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/cendelobening/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun JSON Cleanup Sprint bounty. `main.py` (Python
standard library only) writes the judged entry text to
`/output/entry.txt` (falling back to `./output/entry.txt`), mode 0644.

The entry text is a Node.js 22 standard-library-only program that reads
a JSON array of objects from stdin, keeps the first record for each
`id` (later duplicates are dropped), sorts the survivors by numeric
`id` ascending (negative ids handled numerically), preserves every
field, and writes the resulting JSON array to stdout.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

To try the Node.js program shown in the entry text, save it as
`cleanup.js` and pipe JSON through it:

```sh
echo '[{"id":3,"v":"c"},{"id":-2,"v":"a"},{"id":3,"v":"dup"}]' | node cleanup.js
# [{"id":-2,"v":"a"},{"id":3,"v":"c"}]
```
