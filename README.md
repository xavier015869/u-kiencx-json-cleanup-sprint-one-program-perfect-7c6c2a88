# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun competition](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/xavier015869/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![make.fun reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/xavier015869/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

## The task

The entry is a single text (1–1000 characters) that is itself the source
code of a Node.js 22 program, standard library only. That program reads a
JSON array of objects from stdin, keeps the first record for each `id`
(later duplicates are dropped, even if their data differs), sorts the
survivors by numeric `id` ascending, and writes the resulting JSON array
to stdout with every field preserved.

## How the entry program works

- **Input:** reads all of stdin (`readFileSync(0, "utf8")`) and parses it
  with `JSON.parse`. Input is always valid; an empty array is allowed.
- **First wins:** a single pass indexes records in a `Map` keyed by `id`,
  inserting a record only when its `id` has not been seen yet, so the
  first occurrence survives and later duplicates never overwrite it.
  This is one linear pass — no quadratic rescanning.
- **Numeric sort:** survivors are sorted with an explicit comparison
  (`a.id < b.id ? -1 : a.id > b.id ? 1 : 0`) rather than subtraction, so
  negative ids order numerically and large safe integers stay exact.
- **Output discipline:** writes exactly `JSON.stringify(sorted)` to
  stdout — the resulting JSON array and nothing else, no logging or
  extra noise. All fields of each surviving record are preserved as-is,
  including nested values.

## Running

```sh
python3 main.py
```

This writes the entry text to `/output/entry.txt`. The entry text can
then be run as a Node.js program, e.g. `node entry.mjs < records.json`.

---

Built for a [make.fun](https://make.fun/r/9d3wsaqp) bounty — join via my
referral link: https://make.fun/r/9d3wsaqp
