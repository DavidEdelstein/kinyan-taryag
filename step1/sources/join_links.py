#!/usr/bin/env python3
"""Reassemble the two oversize frozen sources from their split parts.

Upload size limits require storing two frozen Sefaria sources split:
- sefer-hamitzvot-links.json (~57 MB link graph) -> links-parts/
- sefer-hachinuch.json (~6 MB) -> chinuch-parts/
The data is unchanged; this script merges the parts back into the single
files the builders and verifiers expect:

    python3 step1/sources/join_links.py

Run once after cloning, before running any verifier.
"""
import glob
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def main():
    merged = {}
    for path in sorted(glob.glob(os.path.join(HERE, "links-parts", "*.json"))):
        merged.update(load(path))
    out = os.path.join(HERE, "sefer-hamitzvot-links.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(merged, f, ensure_ascii=False)
    print(f"wrote {out}: {len(merged)} entries")

    parts = os.path.join(HERE, "chinuch-parts")
    chinuch = load(os.path.join(parts, "sefer-hachinuch.part00.json"))
    versions = []
    vi = 0
    while os.path.exists(os.path.join(parts, f"sefer-hachinuch-version{vi}.meta.json")):
        version = load(os.path.join(parts, f"sefer-hachinuch-version{vi}.meta.json"))
        text = []
        for path in sorted(glob.glob(os.path.join(parts, f"sefer-hachinuch-version{vi}-text.part*.json"))):
            text.extend(load(path))
        version["text"] = text
        versions.append(version)
        vi += 1
    chinuch["versions"] = versions
    out = os.path.join(HERE, "sefer-hachinuch.json")
    with open(out, "w", encoding="utf-8") as f:
        json.dump(chinuch, f, ensure_ascii=False)
    print(f"wrote {out}: {len(versions)} versions")


if __name__ == "__main__":
    main()
