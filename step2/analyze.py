#!/usr/bin/env python3
"""Parse the draft mesechtos mapping and audit every entry against v2."""
import json, re, sys, unicodedata
from pathlib import Path

DRAFT = Path.home() / "workspace/user/files/mesechtos-taryag-mapping__1__0_quc6.md"
V2 = Path.home() / "workspace/goals/rambam-reference-app/step1/data/mitzvot-canonical-v2.json"
OUT = Path.home() / "workspace/goals/rambam-reference-app/step2/audit.json"

def clean(s):
    # strip bidi controls and isolate marks
    return "".join(c for c in s if unicodedata.category(c) != "Cf")

data = json.loads(V2.read_text())
recs = {(r["type"], r["rambam_number"]): r for r in data["records"]}
by_chinuch = {}
for r in data["records"]:
    if r.get("chinuch"):
        by_chinuch[r["chinuch"]["number"]] = r

def expand(spec):
    """'442/443/444' -> [442,443,444]; '188–206' or '188-206' -> range list; '91' -> [91]"""
    spec = spec.strip()
    if "/" in spec:
        return [int(x) for x in spec.split("/")]
    m = re.fullmatch(r"(\d+)\s*[–—-]\s*(\d+)", spec)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        return list(range(a, b + 1))
    return [int(spec)]

ASEH = "עֲשֵׂה"; LO = "לֹא תַעֲשֶׂה"
pair_re = re.compile(
    r"Ch\s+([0-9/–—\- ]+?)\s*·\s*Rm\s+([0-9/–—\- ]+?)\s+(עֲשֵׂה|לֹא תַעֲשֶׂה)\s+—\s+(.*?)$"
)

STOP = set("the a an of to not on in for and or his her it its with from by at as is are was were one ones".split())
def toks(s):
    return {w for w in re.findall(r"[a-z']+", s.lower()) if w not in STOP and len(w) > 2}

def desc_score(draft_desc, rec):
    dt = toks(draft_desc)
    if not dt: return 1.0
    cand = ""
    if rec.get("chinuch"): cand += " " + (rec["chinuch"].get("title_en") or "")
    cand += " " + (rec.get("mishneh_torah_intro_en") or "")
    ct = toks(cand)
    return len(dt & ct) / len(dt)

lines = DRAFT.read_text().splitlines()
seder = mesechta = None
entries = []
for ln, raw in enumerate(lines, 1):
    line = clean(raw)
    m = re.match(r"##\s+SEDER\s+(.*)", line)
    if m: seder = m.group(1).strip()
    m = re.match(r"###\s+(.*)", line)
    if m: mesechta = m.group(1).strip()
    for pm in pair_re.finditer(line):
        chs, rms, pol, desc = pm.group(1), pm.group(2), pm.group(3), pm.group(4).strip()
        chl, rml = expand(chs), expand(rms)
        entries.append(dict(line=ln, seder=seder, mesechta=mesechta, raw=raw.strip(),
                            ch_spec=chs.strip(), rm_spec=rms.strip(),
                            ch_list=chl, rm_list=rml,
                            polarity="aseh" if pol == ASEH else "lo-saaseh",
                            desc=desc))

results = []
for e in entries:
    chl, rml = e["ch_list"], e["rm_list"]
    if len(chl) == len(rml):
        pairs = list(zip(chl, rml)); mode = "zip"
    elif len(chl) == 1 and len(rml) > 1:
        pairs = [(chl[0], r) for r in rml]; mode = "cluster-1ch"
    elif len(rml) == 1 and len(chl) > 1:
        pairs = [(c, rml[0]) for c in chl]; mode = "cluster-1rm"
    else:
        pairs = []; mode = "UNEVEN"
    checks = []
    for ch, rm in pairs:
        rec = recs.get((e["polarity"], rm))
        item = dict(ch=ch, rm=rm)
        if rec is None:
            # impossible or wrong polarity?
            other = recs.get(("lo-saaseh" if e["polarity"] == "aseh" else "aseh", rm))
            item["status"] = "NO_RECORD"
            item["other_polarity_record"] = other["id"] if other else None
            if other and other.get("chinuch"):
                item["other_chinuch"] = other["chinuch"]["number"]
        else:
            item["record"] = rec["id"]
            vc = rec["chinuch"]["number"] if rec.get("chinuch") else None
            item["v2_chinuch"] = vc
            item["score"] = round(desc_score(e["desc"], rec), 2)
            if vc == ch:
                item["status"] = "OK" if item["score"] >= 0.25 else "OK_LOW_DESC"
            else:
                item["status"] = "PAIRING_MISMATCH"
                alt = by_chinuch.get(ch)
                item["record_holding_draft_ch"] = alt["id"] if alt else None
                if alt:
                    item["alt_score"] = round(desc_score(e["desc"], alt), 2)
                    item["alt_intro"] = (alt.get("mishneh_torah_intro_en") or "")[:110]
                item["v2_intro"] = (rec.get("mishneh_torah_intro_en") or "")[:110]
        checks.append(item)
    results.append(dict(entry=e, mode=mode, checks=checks))

OUT.write_text(json.dumps(results, ensure_ascii=False, indent=1))
n_pairs = sum(len(r["checks"]) for r in results)
from collections import Counter
c = Counter(i["status"] for r in results for i in r["checks"])
print(f"entry-lines parsed: {len(results)}; atomic pairs: {n_pairs}")
print(c)
print("\n--- non-OK pairs ---")
for r in results:
    for i in r["checks"]:
        if i["status"] != "OK":
            e = r["entry"]
            print(f"L{e['line']} [{e['mesechta']}] mode={r['mode']} {i}")
            print(f"    draft: Ch {e['ch_spec']} · Rm {e['rm_spec']} {e['polarity']} — {e['desc'][:90]}")
