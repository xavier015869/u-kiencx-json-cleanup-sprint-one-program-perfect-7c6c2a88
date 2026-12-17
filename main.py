"""Entry for the JSON Cleanup Sprint bounty.

Writes one text to /output/entry.txt: the source code of a Node.js 22
program (standard library only) that reads a JSON array of records from
stdin, keeps the first record for each id, sorts the survivors by id
ascending, and writes the resulting JSON array to stdout.

The bounty gate accepts an entry text of 1 to 1000 characters, so the
length is checked explicitly before writing instead of relying on the
grader to reject an over-long (or accidentally empty) text.  The Node
program itself uses a comparison-based comparator rather than
subtraction (``a.id - b.id``): subtraction can lose precision near
``Number.MAX_SAFE_INTEGER`` and would misorder adjacent large ids,
whereas ``<`` / ``>`` comparisons on safe integers stay exact and also
order negative ids numerically.
"""

import os

ENTRY = """import { readFileSync } from "node:fs";

const records = JSON.parse(readFileSync(0, "utf8"));

// Keep the first record for each id; later duplicates are dropped,
// even if their other fields differ.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) {
    firstById.set(record.id, record);
  }
}

// Sort by id ascending. Comparing (not subtracting) keeps large
// safe integers exact, and negatives order numerically.
const sorted = [...firstById.values()].sort((a, b) =>
  a.id < b.id ? -1 : a.id > b.id ? 1 : 0
);

// Write exactly the resulting JSON array, nothing else.
process.stdout.write(JSON.stringify(sorted));
"""


def main():
    # Fail loudly here rather than submitting a text the 1-1000
    # character gate would reject.
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} outside 1..1000"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY)


if __name__ == "__main__":
    main()
