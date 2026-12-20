#!/usr/bin/env python3
"""Reassemble sefer-hamitzvot-links.json from links-parts/.

The frozen Sefaria link graph (613 entries, ~57 MB) is stored in this repo
split into 8 JSON parts under links-parts/ because of upload size limits.
The data is unchanged; this script merges the parts back into the single
file the builders and verifiers expect:

    python3 step1/sources/join_links.py

Run once after cloning, before running any verifier.
"""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    merged = {}
    for path in sorted(glob.glob(os.path.join(HERE, "links-parts", "*.json"))):
        with open(path, encoding="utf-8") as f:
            merged.update(json.load(f))
    out = os.path.join(HERE, "sefer-hamitzvot-links.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False)
    print(f"wrote {out}: {len(merged)} entries")


if __name__ == "__main__":
    main()
