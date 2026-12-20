#!/usr/bin/env python3
"""Verify the four Kinyan Taryag lists against mitzvot-canonical-v3.json,
the frozen HaMichlol parsha listing, and the frozen Shorashim source."""
import json, re, sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
V3 = json.loads((ROOT / "step1/data/mitzvot-canonical-v3.json").read_text())
SHO = json.loads((ROOT / "step1/sources/sefer-hamitzvot-shorashim.json").read_text())
RECS = V3["records"]
BY_ID = {r["id"]: r for r in RECS}
BY_CHINUCH = {r["chinuch"]["number"]: r for r in RECS if r.get("chinuch")}
HAKDAMAH_TOTALS = [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74]
fails = []
def check(cond, msg):
    if not cond: fails.append(msg)
    return cond
def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()
def norm(s): return re.sub(r"\s+", " ", clean(s)).strip()

# ---- parsha assignment (independent re-parse of the frozen listing) ----
sys.path.insert(0, str(BASE))
import build_lists as B
PARSHA_OF = B.PARSHA_OF
check(sorted(PARSHA_OF) == list(range(1, 614)), "parsha source does not cover 1-613 exactly once")

# ---- List 1 ----
t1 = (BASE / "list-chinuch-by-parsha.md").read_text()
nums = [int(m.group(1)) for m in re.finditer(r"\*\*Chinuch (\d+)\*\*", t1)]
check(sorted(nums) == list(range(1, 614)), f"list1: simanim coverage wrong ({len(nums)} lines)")
check(len(nums) == len(set(nums)), "list1: duplicate simanim")
xref = 0
cur_parsha = None
for line in t1.splitlines():
    m = re.match(r"### Parshas (.+?) \(", line)
    if m: cur_parsha = m.group(1)
    m = re.search(r"\*\*Chinuch (\d+)\*\*", line)
    if m:
        n = int(m.group(1))
        check(PARSHA_OF.get(n) == cur_parsha, f"list1: siman {n} under wrong parsha ({cur_parsha} vs {PARSHA_OF.get(n)})")
        if n == 487:
            check("No Rambam counterpart" in line, "list1: 487 lacks no-counterpart note")
        else:
            r = BY_CHINUCH[n]
            want = f"Rambam: {'Aseh' if r['type']=='aseh' else 'Lo Saaseh'} {r['rambam_number']}"
            check(want in line, f"list1: siman {n} cross-ref mismatch (want {want})")
            xref += 1
check("Lo Saaseh 148" in t1, "list1: closing note on lo-saaseh-148 missing")
print(f"list1: {len(nums)} siman lines, {xref} Rambam cross-refs checked")

# ---- List 2 ----
t2 = (BASE / "list-yad-hachazaka.md").read_text()
seen = {}
cur_sefer = None
per_sefer = {}
# heading-count checks: every Sefer and Hilchos heading's stated count must
# equal the entries actually under it and the v3 group size
V3_GROUPS = {}
for r in RECS:
    V3_GROUPS[(r["yad"]["sefer_no"], r["yad"]["hilchos_en"])] = V3_GROUPS.get((r["yad"]["sefer_no"], r["yad"]["hilchos_en"]), 0) + 1
cur_hilchos = None
hilchos_entries = {}
sefer_claimed = {}
for line in t2.splitlines():
    m = re.match(r"## (\d+)\. .* — (\d+) mitzvos$", line)
    if m:
        cur_sefer = int(m.group(1)); sefer_claimed[cur_sefer] = int(m.group(2)); cur_hilchos = None
        continue
    m = re.match(r"## (\d+)\. ", line)
    if m: cur_sefer = int(m.group(1)); cur_hilchos = None; continue
    m = re.match(r"### (.+?) \(.*\) — (\d+) mitzvos$", line)
    if m:
        cur_hilchos = (cur_sefer, m.group(1), int(m.group(2)))
        hilchos_entries[cur_hilchos] = 0
        continue
    m = re.search(r"· Rambam: (Aseh|Lo Saaseh) (\d+) · Chinuch: (\d+|—)", line)
    if m:
        if cur_hilchos is not None: hilchos_entries[cur_hilchos] += 1
        rid = f"{'aseh' if m.group(1)=='Aseh' else 'lo-saaseh'}-{m.group(2)}"
        check(rid not in seen, f"list2: duplicate {rid}")
        seen[rid] = cur_sefer
        r = BY_ID[rid]
        check(r["yad"]["sefer_no"] == cur_sefer, f"list2: {rid} under wrong sefer")
        want_ch = str(r["chinuch"]["number"]) if r.get("chinuch") else "—"
        check(m.group(3) == want_ch, f"list2: {rid} chinuch mismatch")
        per_sefer[cur_sefer] = per_sefer.get(cur_sefer, 0) + 1
check(len(seen) == 613, f"list2: {len(seen)} records, want 613")
totals = [per_sefer.get(i, 0) for i in range(1, 15)]
check(totals == HAKDAMAH_TOTALS, f"list2: per-sefer totals {totals} != Hakdamah")
for sno, claimed in sefer_claimed.items():
    check(claimed == per_sefer.get(sno, 0), f"list2: sefer {sno} heading claims {claimed}, actual {per_sefer.get(sno, 0)}")
check(len(sefer_claimed) == 14, f"list2: {len(sefer_claimed)} sefer headings carry counts, want 14")
for (sno, hen, claimed), actual in hilchos_entries.items():
    check(claimed == actual, f"list2: '{hen}' heading claims {claimed}, entries under it: {actual}")
    check(V3_GROUPS.get((sno, hen)) == claimed, f"list2: '{hen}' heading claims {claimed}, v3 group size: {V3_GROUPS.get((sno, hen))}")
check(len(hilchos_entries) == len(V3_GROUPS), f"list2: {len(hilchos_entries)} hilchos headings, v3 has {len(V3_GROUPS)} groups")
print(f"list2: {len(seen)} records, per-sefer totals {totals}; heading counts verified for {len(sefer_claimed)} sefarim + {len(hilchos_entries)} hilchos")

# ---- List 3 ----
# Lists use David's transliterated book names (Bereishis/Shemos/Vayikra/Bamidbar/Devarim);
# v3's English fields use the English names. Denormalize for comparison only.
def denorm(s):
    for heb, eng in [("Bereishis", "Genesis"), ("Shemos", "Exodus"), ("Vayikra", "Leviticus"),
                     ("Bamidbar", "Numbers"), ("Devarim", "Deuteronomy")]:
        s = s.replace(heb, eng)
    return s
t3 = denorm((BASE / "list-sefer-hamitzvos.md").read_text())
sections = re.split(r"## (Positive|Negative) Commandments", t3)
counts = {}
for i in range(1, len(sections), 2):
    typ = "aseh" if sections[i] == "Positive" else "lo-saaseh"
    lines = [l for l in sections[i + 1].splitlines() if re.match(r"^\d+\. ", l)]
    ns = [int(re.match(r"^(\d+)\. ", l).group(1)) for l in lines]
    want = list(range(1, 249)) if typ == "aseh" else list(range(1, 366))
    check(ns == want, f"list3: {typ} numbering wrong")
    for l in lines:
        n = int(re.match(r"^(\d+)\. ", l).group(1))
        r = BY_ID[f"{typ}-{n}"]
        check(clean(r["mishneh_torah_intro_en"]) in l, f"list3: {typ}-{n} description mismatch")
        check(clean(r["mishneh_torah_intro_he"]) in l, f"list3: {typ}-{n} Hebrew mismatch")
    counts[typ] = len(lines)
print(f"list3: aseh {counts.get('aseh')}, lo-saaseh {counts.get('lo-saaseh')}")

# ---- Shorashim guide ----
he_full = norm(" ".join(clean(p) for sec in [v for v in SHO["versions"] if v["language"] == "he"][0]["text"] for p in sec))
t4 = (BASE / "shorashim-guide.md").read_text()
titles = re.findall(r"\*\*The Rambam's title:\*\* (.+)", t4)
quotes = re.findall(r"^> (.+)$", t4, re.M)
check(len(titles) == 14, f"shorashim: {len(titles)} titles, want 14")
check(len(quotes) == 14, f"shorashim: {len(quotes)} quotes, want 14")
for i, s in enumerate(titles + quotes, 1):
    check(norm(s) in he_full, f"shorashim: quote/title #{i} not found literally in frozen source: {s[:60]}")
print(f"shorashim: 14 titles + 14 quote snippets checked literally against frozen source")

# ---- Book-name convention (David, 2026-12-03): no English book names in any list ----
for fname in ["list-chinuch-by-parsha.md", "list-yad-hachazaka.md", "list-sefer-hamitzvos.md", "shorashim-guide.md"]:
    raw = (BASE / fname).read_text()
    bad = re.findall(r"\b(?:Genesis|Exodus|Leviticus|Numbers|Deuteronomy)\b", raw)
    check(not bad, f"{fname}: {len(bad)} English book-name occurrences (convention: Bereishis/Shemos/Vayikra/Bamidbar/Devarim)")
print("book-name convention: no English book names in any of the four lists")

if fails:
    print(f"\nFAIL ({len(fails)}):")
    for f in fails[:30]: print(" -", f)
    sys.exit(1)
print("\nRESULT: PASS")
