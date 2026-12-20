#!/usr/bin/env python3
"""Add mitzvah counts to the mesechta and seder headings of
mesechtos-taryag-mapping-v2.md (David's request, 2026-12-03), and insert the
counting-method note. Deterministic and idempotent: headings already carrying
a count have it recomputed and replaced.

Counting rule (mirrored independently in verify_mapping.py):
- Only lines inside SEDER sections count (preamble and TO-DO excluded).
- A count is the number of atomic Chinuch·Rambam pairs in entry lines
  (the pair format parsed by verify_mapping.py): a range/cluster line counts
  as its atomic pairs, including the one "(approx. range)" line (Yevamos
  arayot: 19 atomic pairs).
- Lines marked *Cross-reference:* do not count (their full entry sits under
  the primary mesechta). Prose mentions that never pair a Chinuch number
  with a Rambam number in entry format do not count either.
"""
import re, unicodedata
from pathlib import Path

MAP = Path(__file__).resolve().parent / "mesechtos-taryag-mapping-v2.md"

def clean(s):
    return "".join(c for c in s if unicodedata.category(c) != "Cf")

def expand(spec):
    out = []
    for part in spec.split(","):
        part = part.strip()
        if not part: continue
        if "/" in part:
            out += [int(x) for x in part.split("/")]
        else:
            m = re.fullmatch(r"(\d+)\s*[–—-]\s*(\d+)", part)
            if m: out += list(range(int(m.group(1)), int(m.group(2)) + 1))
            else: out.append(int(part))
    return out

pair_re = re.compile(r"Ch\s+([0-9/–—\-, ]+?)\s*·\s*Rm\s+([0-9/–—\-, ]+?)\s+(עֲשֵׂה|לֹא תַעֲשֶׂה)\s+—\s+(.*?)$")

def atomic_count(line):
    n = 0
    if "*Cross-reference:*" in line:
        return 0
    for pm in pair_re.finditer(line):
        chl, rml = expand(pm.group(1)), expand(pm.group(2))
        if len(chl) == len(rml): n += len(chl)
        elif len(chl) == 1: n += len(rml)
        elif len(rml) == 1: n += len(chl)
        else: n += len(chl)
    return n

lines = MAP.read_text().splitlines()
# pass 1: count
seder_order, mes_order = [], []
counts = {}   # mesechta name -> count
cur_seder = cur_mes = None
in_map = False
for raw in lines:
    line = clean(raw)
    if re.match(r"^## SEDER ", line):
        in_map = True
        cur_seder = re.sub(r"\s+—\s+\d+ mitzvos$", "", line[3:].strip())
        if cur_seder not in seder_order: seder_order.append(cur_seder)
        cur_mes = None
        continue
    if line.startswith("## ") and not line.startswith("###"):
        in_map = False; cur_mes = None; continue
    if in_map:
        m = re.match(r"^###\s+(.*)$", line)
        if m:
            cur_mes = re.sub(r"\s+—\s+\d+ mitzvos$", "", m.group(1).strip())
            mes_order.append((cur_seder, cur_mes))
            counts.setdefault(cur_mes, 0)
            continue
        if cur_mes is not None:
            counts[cur_mes] += atomic_count(line)
seder_totals = {}
for s, mname in mes_order:
    seder_totals[s] = seder_totals.get(s, 0) + counts[mname]
grand = sum(seder_totals.values())

# pass 2: rewrite headings
out = []
in_map = False
for raw in lines:
    line = clean(raw)
    if re.match(r"^## SEDER ", line):
        in_map = True
        name = re.sub(r"\s+—\s+\d+ mitzvos$", "", line[3:].strip())
        out.append(f"## {name} — {seder_totals[name]} mitzvos")
        continue
    if line.startswith("## ") and not line.startswith("###"):
        in_map = False
    if in_map and line.startswith("### "):
        name = re.sub(r"\s+—\s+\d+ mitzvos$", "", line[4:].strip())
        out.append(f"### {name} — {counts[name]} mitzvos")
        continue
    out.append(raw)
text = "\n".join(out) + "\n"

# method note (insert once, right before the first SEDER heading)
note = (f"**Heading counts (added 2026-12-03):** each mesechta heading shows how many mitzvos are listed under it, "
        f"and each seder heading its seder total — **{grand} counted pairs** in all. Counting method: a count is the number of "
        "atomic Chinuch·Rambam pairs in the entry lines under the heading; a line giving a range or cluster counts as its "
        "atomic pairs (so the Yevamos arayot line marked \"(approx. range)\" counts as its 19 atomic pairs). Entries marked "
        "tangential count. Lines marked *Cross-reference:* do not count (e.g. Eglah Arufah under Sanhedrin — its full entry "
        "is under Sotah), and prose mentions that never pair a Chinuch number with a Rambam number in entry format do not "
        "count. The counts are checked mechanically by `verify_mapping.py`.")
if "Heading counts (added 2026-12-03)" not in text:
    text = text.replace("## SEDER ZERAIM", note + "\n\n## SEDER ZERAIM", 1)
MAP.write_text(text)
print("seder totals:", seder_totals)
print("grand total:", grand)
print("mesechtos:", len(mes_order))
