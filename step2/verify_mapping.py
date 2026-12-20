#!/usr/bin/env python3
"""Mechanically re-check mesechtos-taryag-mapping-v2.md against the verified
Step 1 dataset (mitzvot-canonical-v2.json):
- every Rm ref resolves to a real record of the labeled polarity
- every Chinuch pairing equals v2's verified pairing for that record
- the one '(approx. range)' line is checked set-wise
Prints PASS/FAIL with counts."""
import json, re, sys, unicodedata
from pathlib import Path

MAP = Path.home() / "workspace/goals/rambam-reference-app/step2/mesechtos-taryag-mapping-v2.md"
DRAFT = Path.home() / "workspace/user/files/mesechtos-taryag-mapping__1__0_quc6.md"
V2 = Path.home() / "workspace/goals/rambam-reference-app/step1/data/mitzvot-canonical-v2.json"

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

data = json.loads(V2.read_text())
recs = {(r["type"], r["rambam_number"]): r for r in data["records"]}

pair_re = re.compile(r"Ch\s+([0-9/–—\-, ]+?)\s*·\s*Rm\s+([0-9/–—\-, ]+?)\s+(עֲשֵׂה|לֹא תַעֲשֶׂה)\s+—\s+(.*?)$")

text = MAP.read_text()
draft_text = DRAFT.read_text()
# v2 mesechta headings carry a trailing " — N mitzvos" count (added 2026-12-03);
# strip it before comparing the mesechta list against the draft's plain headings
mesechtos = [re.sub(r"\s+—\s+\d+ mitzvos$", "", h) for h in re.findall(r"^###\s+(.*)$", text, re.M)]
draft_mesechtos = re.findall(r"^###\s+(.*)$", draft_text, re.M)

pairs = fails = 0
problems = []
for ln, raw in enumerate(text.splitlines(), 1):
    line = clean(raw)
    for pm in pair_re.finditer(line):
        chl, rml = expand(pm.group(1)), expand(pm.group(2))
        pol = "aseh" if pm.group(3) == "עֲשֵׂה" else "lo-saaseh"
        if "(approx. range)" in line:
            got = set()
            ok = True
            for rm in rml:
                rec = recs.get((pol, rm))
                if rec is None or not rec.get("chinuch"): ok = False; break
                got.add(rec["chinuch"]["number"])
            pairs += 1
            if not (ok and got == set(chl)):
                fails += 1; problems.append(f"L{ln}: approx-range set mismatch: got {sorted(got)} vs Ch {chl}")
            continue
        if len(chl) == len(rml):
            zipped = zip(chl, rml)
        elif len(chl) == 1:
            zipped = [(chl[0], r) for r in rml]
        elif len(rml) == 1:
            zipped = [(c, rml[0]) for c in chl]
        else:
            pairs += 1; fails += 1
            problems.append(f"L{ln}: uneven lists Ch {chl} vs Rm {rml}")
            continue
        for ch, rm in zipped:
            pairs += 1
            rec = recs.get((pol, rm))
            if rec is None:
                fails += 1; problems.append(f"L{ln}: no {pol} record Rm {rm} (Ch {ch})")
            elif not rec.get("chinuch"):
                fails += 1; problems.append(f"L{ln}: {rec['id']} has no Chinuch in v2 (mapping claims Ch {ch})")
            elif rec["chinuch"]["number"] != ch:
                fails += 1; problems.append(f"L{ln}: pairing mismatch {rec['id']} is Ch {rec['chinuch']['number']}, mapping claims Ch {ch}")

print(f"mesechtos in v2 mapping: {len(mesechtos)} (draft: {len(draft_mesechtos)}; identical list: {mesechtos == draft_mesechtos})")
print(f"atomic Ch/Rm pairs checked: {pairs}")
print(f"failures: {fails}")
for p in problems: print("  FAIL:", p)

# ---- heading counts (added 2026-12-03) ----
# Independent recount of the counts printed in the mesechta/seder headings.
# Atomic semantics: a range/cluster entry line counts as its atomic pairs
# (incl. the "(approx. range)" arayot line = 19); lines marked
# *Cross-reference:* and prose mentions outside the entry format do not
# count; only SEDER sections are counted (preamble/TO-DO excluded).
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

h_fails = []
mes_claimed, seder_claimed = {}, {}
mes_actual, seder_actual = {}, {}
cur_seder = cur_mes = None
in_map = False
for raw in text.splitlines():
    line = clean(raw)
    m = re.match(r"^## (SEDER .+?) — (\d+) mitzvos$", line)
    if m:
        in_map = True; cur_seder = m.group(1); seder_claimed[cur_seder] = int(m.group(2)); cur_mes = None
        continue
    if line.startswith("## ") and not line.startswith("###"):
        in_map = False; cur_mes = None; continue
    if in_map:
        m = re.match(r"^###\s+(.+?) — (\d+) mitzvos$", line)
        if m:
            cur_mes = m.group(1); mes_claimed[cur_mes] = int(m.group(2)); mes_actual[cur_mes] = 0
            continue
        if cur_mes is not None:
            c = atomic_count(line)
            mes_actual[cur_mes] += c
            seder_actual[cur_seder] = seder_actual.get(cur_seder, 0) + c
for name, claimed in mes_claimed.items():
    if mes_actual.get(name) != claimed:
        h_fails.append(f"heading count: {name} claims {claimed}, recount {mes_actual.get(name)}")
for name, claimed in seder_claimed.items():
    if seder_actual.get(name) != claimed:
        h_fails.append(f"heading count: {name} claims {claimed}, recount {seder_actual.get(name)}")
grand_actual = sum(mes_actual.values())
grand_claimed = sum(seder_claimed.values())
if grand_actual != grand_claimed:
    h_fails.append(f"heading counts: seder totals sum to {grand_claimed}, mesechta recount total {grand_actual}")
note_m = re.search(r"\*\*(\d+) counted pairs\*\*", text)
if not note_m or int(note_m.group(1)) != grand_actual:
    h_fails.append(f"method note total {note_m.group(1) if note_m else 'missing'} != recount {grand_actual}")
if len(mes_claimed) != 63: h_fails.append(f"heading counts: {len(mes_claimed)} mesechta headings carry counts, want 63")
if len(seder_claimed) != 6: h_fails.append(f"heading counts: {len(seder_claimed)} seder headings carry counts, want 6")
print(f"heading counts: {len(mes_claimed)} mesechtos + {len(seder_claimed)} sedarim checked; grand total {grand_actual} counted pairs")
print(f"heading-count failures: {len(h_fails)}")
for p in h_fails: print("  FAIL:", p)

ok = fails == 0 and not h_fails and mesechtos == draft_mesechtos
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
