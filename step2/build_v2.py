#!/usr/bin/env python3
"""Build mesechtos-taryag-mapping-v2.md from the draft by applying the
adjudicated Step 2 corrections. Each correction is keyed by a unique
substring of the cleaned draft line; the script asserts exactly one match.
Judgment-flag lines get a ⚑Jn marker appended, values unchanged."""
import re, unicodedata
from pathlib import Path

DRAFT = Path.home() / "workspace/user/files/mesechtos-taryag-mapping__1__0_quc6.md"
OUT = Path.home() / "workspace/goals/rambam-reference-app/step2/mesechtos-taryag-mapping-v2.md"
ASEH = "עֲשֵׂה"; LO = "לֹא תַעֲשֶׂה"

def clean(s):
    return "".join(c for c in s if unicodedata.category(c) != "Cf")

# (unique substring in cleaned line, replacement line(s))
CORRECTIONS = [
    ("Ch 84 · Rm 134/135", [f"- Ch 84/112 · Rm 134/135 {ASEH} — Letting the land lie fallow / resting in the 7th year (Shemot 23:11)"]),
    ("Ch 477 · Rm 141", [f"- Ch 475 · Rm 141 {ASEH} — Shmitat Kesafim, cancelling loans (Devarim 15:2)"]),
    ("Ch 475 · Rm 230", [f"- Ch 477 · Rm 230 {LO} — not to demand loan repayment after Shmitah (Devarim 15:2)"]),
    ("Ch 315 · Rm 327", [f"- Ch 315 · Rm 329 {LO} — not to work on Yom Kippur (Vayikra 23:31)"]),
    ("Ch 319/323 · Rm 328/329", [f"- Ch 319/323 · Rm 327/328 {LO} — not to work on the 1st/8th day of Sukkot (Vayikra 23:35–36)"]),
    ("Ch 598 · Rm 80", [f"- Ch 598 · Rm 216 {ASEH} — Yibum, levirate marriage (Devarim 25:5)"]),
    ("Ch 599 · Rm 81", [f"- Ch 599 · Rm 217 {ASEH} — Chalitzah (Devarim 25:7–9)"]),
    ("Ch 188–206 · Rm 330–345", [f"- Ch 188–206 · Rm 330–345, 351–353 {LO} — the forbidden relations/arayot and related sexual prohibitions (approx. range) (Vayikra 18:6–23)"]),
    ("Ch 552 · Rm 70 ⁧עֲשֵׂה⁩ — Kiddushin, betrothal".replace(" ⁧⁩", ""), None),  # placeholder removed below
    ("Ch 61/557 · Rm 300–302", [f"- Ch 61/557 · Rm 220/218 {ASEH} — the seducer/violator of an unbetrothed virgin (Shemot 22:15–16; Devarim 22:28–29)"]),
    ("Ch 575 · Rm 203", [f"- Ch 575 · Rm 94 {ASEH} — fulfilling one's utterance (Devarim 23:24)"]),
    ("Ch 406 · Rm 206", [f"- Ch 406 · Rm 95 {ASEH} — rules for annulment of vows (Bamidbar 30:2–17)"]),
    ("Ch 374 · Rm 593", [f"- Ch 374 · Rm 92 {ASEH} — letting the hair grow (Bamidbar 6:5)"]),
    ("Ch 377 · Rm 597", [f"- Ch 377 · Rm 93 {ASEH} — shaving the hair and bringing offerings at completion (Bamidbar 6:9, 18)"]),
    ("Ch 375/376 · Rm 207/208", [f"- Ch 376/375 · Rm 207/208 {LO} — not to defile himself for the dead / enter a structure with a corpse (Bamidbar 6:6–7)"]),
    ("Ch 365 · Rm 74", [f"- Ch 365 · Rm 223 {ASEH} — the sotah procedure for a woman suspected of adultery (Bamidbar 5:30)"]),
    ("Ch 579 · Rm 77", [f"- Ch 579 · Rm 222 {ASEH} — divorce by written document (Devarim 24:1)"]),
    ("Ch 343 · Rm 235/237", [
        f"- Ch 343 · Rm 235 {LO} — not to lend at interest to a fellow Jew (Vayikra 25:37)",
        f"- Ch 68 · Rm 237 {LO} — not to intermediate/facilitate an interest loan between borrower and lender (Shemot 22:24)",
    ]),
    ("Ch 225 · Rm 247", [f"- Ch 225 · Rm 248 {LO} — not to falsely deny holding another's property (Vayikra 19:11)"]),
    ("Ch 226 · Rm 248", [f"- Ch 226 · Rm 249 {LO} — not to swear in denial of a monetary claim (Vayikra 19:11)"]),
    ("Ch 227 · Rm 249", [f"- Ch 227 · Rm 61 {LO} — not to swear falsely (Vayikra 19:12)"]),
    ("Ch 285 · Rm 91–97", [f"- Ch 285/289/288/290/494/292/287 · Rm 91/92/93/94/95/96/97 {LO} — the blemished-animal cluster: not to consecrate, blemish, sprinkle, slaughter, or incinerate a blemished offering (Vayikra 22:20–25)"]),
    ("Ch 143 · Rm 129–132", [f"- Ch 167/145/215/144 · Rm 129/130/131/132 {LO} — not to eat piggul, notar, or sacrifices that became impure (Vayikra 7:18–20)"]),
    ("Ch 154 · Rm 172–179", [f"- Ch 154/156/157/471/162/165/163/164 · Rm 172/173/174/175/176/177/178/179 {LO} — the cluster of prohibitions on unclean animals, fish, fowl, and swarming things (Vayikra 11:4–43)"]),
    ("Ch 133 · Rm 82", [f"- Ch 133 · Rm 81 {LO} — not to extinguish the Altar's fire (Vayikra 6:6)"]),
    ("Ch 179 · Rm 75", [f"- Ch 179 · Rm 74 {ASEH} — the offering brought by a zav upon healing (Vayikra 15:14)"]),
    ("Ch 183 · Rm 77", [f"- Ch 183 · Rm 75 {ASEH} — the offering brought by a zavah upon healing (Vayikra 15:29)"]),
]
CORRECTIONS = [c for c in CORRECTIONS if c[1] is not None]

# Kiddushin/Kesubos Rm 70 lines occur twice with different descriptions; handle by desc substring
SPECIAL = [
    ("Kiddushin, betrothal", f"- Ch 552 · Rm 213 {ASEH} — Kiddushin, betrothal (Devarim 24:1)"),
    ("acquiring a wife via Kiddushin", f"- Ch 552 · Rm 213 {ASEH} — acquiring a wife via Kiddushin — process-side counterpart to Kesubos (Devarim 24:1)"),
]

# prose line in Bava Metzia (trailing paired reference) — replace whole line
BM_PROSE_KEY = "paired with Ch 540/541 · Rm 203"
BM_PROSE_NEW = (f"- Ch 80 · Rm 202 {ASEH} — helping unload a fallen animal (Shemot 23:5), "
                f"paired with Ch 541 · Rm 203 {ASEH} — helping load a fallen animal's burden (Devarim 22:4), "
                f"and Ch 540 · Rm 270 {LO} — not to leave an animal fallen under its load (Devarim 22:4)")

FLAGS = [  # (substring, marker)
    ("Ch 530 · Rm 181", "⚑J1"),
    ("Eved Ivri/Eved Canaani laws (Chinuch 42–46", "⚑J2"),
    ("Ch 589 · Rm 287", "⚑J3"),
]

lines = DRAFT.read_text().splitlines()
cleaned = [clean(l) for l in lines]
used = set()

def find(key):
    hits = [i for i, c in enumerate(cleaned) if key in c and i not in used]
    assert len(hits) == 1, f"key {key!r}: {len(hits)} matches"
    used.add(hits[0])
    return hits[0]

for key, newlines in CORRECTIONS:
    i = find(key)
    lines[i:i+1] = newlines
    # rebuild cleaned/used bookkeeping after splice: recompute
    cleaned = [clean(l) for l in lines]
    used = set(range(0, 0))  # reset; keys are unique so re-find is safe
    # mark all already-applied by re-scanning for new content is unnecessary:
    # subsequent keys do not overlap corrected text (asserted by unique match)

for key, newline in SPECIAL:
    hits = [i for i, c in enumerate([clean(l) for l in lines]) if key in c]
    assert len(hits) == 1, f"special {key!r}: {len(hits)}"
    lines[hits[0]] = newline

i = [n for n, l in enumerate(lines) if BM_PROSE_KEY in clean(l)]
assert len(i) == 1
lines[i[0]] = BM_PROSE_NEW

for key, marker in FLAGS:
    hits = [n for n, l in enumerate(lines) if key in clean(l)]
    assert len(hits) == 1, f"flag {key!r}: {len(hits)}"
    lines[hits[0]] = lines[hits[0]].rstrip() + f" {marker}"

text = "\n".join(lines) + "\n"

header_note = (
    "> **Step 2 version (2026-11-30).** Every Ch/Rm pairing in this file was re-verified against the "
    "verified Step 1 dataset (`mitzvot-canonical-v2.json`). Mechanical corrections were applied and are "
    "listed, with evidence, in `step2/STEP2-REPORT.md`. Lines marked ⚑J1–⚑J3 carry judgment flags — "
    "the draft's values were left in place; see the report's Judgment Flags section. The draft's own "
    "correction-log claims were re-checked too (see report).\n\n"
)
text = text.replace("---\n\n## SEDER ZERAIM", header_note + "---\n\n## SEDER ZERAIM", 1)
text = text.replace(
    "- [ ] **Full consistency + accuracy re-check pass** across all six sedarim once the mapping is complete — verify every Ch/Rm number pairing and pasuk citation against primary sources rather than the mixed secondary sources used during the build.",
    "- [x] **Full consistency + accuracy re-check pass** — DONE 2026-11-30 (Step 2): every Ch/Rm pairing verified against the verified Step 1 dataset (mitzvot-canonical-v2.json); see step2/STEP2-REPORT.md. Pasuk citations cross-checked; remaining divergences are alternate valid sources (noted in the report).",
)
OUT.write_text(text)
print("wrote", OUT, len(text.splitlines()), "lines")
