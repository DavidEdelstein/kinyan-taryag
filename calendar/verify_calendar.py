#!/usr/bin/env python3
"""Independent verification of the Taryag Yomi perpetual calendar.
Run with the calendar venv: ~/workspace/venvs/calendar/bin/python verify_calendar.py
"""
import json, sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
cal = json.loads((HERE / "taryag-yomi-calendar.json").read_text())
days = cal["days"]
failures = []

def check(cond, msg):
    print(("PASS " if cond else "FAIL ") + msg)
    if not cond:
        failures.append(msg)

# 1. All 613 exactly once, in order
seq = [n for e in days for n in e["chinuch"]]
check(seq == list(range(1, 614)), "all 613 mitzvos exactly once, in Chinuch order")

# 2. Learning/chazara counts in template
types = Counter(e["type"] for e in days)
check(len(days) == 355, f"template 355 days (got {len(days)})")
check(types["learning"] + types["siyum"] == 307,
      f"307 learning days (got {types['learning'] + types['siyum']})")
check(types["chazara"] == 48, f"48 template chazara (got {types['chazara']})")
check(types["siyum"] == 1 and days[-2]["type"] == "siyum"
      and days[-2]["date"] == "14 Adar" and days[-2]["chinuch"] == [613],
      "siyum Chinuch 613 alone on 14 Adar (Purim)")
check(days[0]["date"] == "16 Adar" and days[0]["chinuch"] == [1, 2],
      "cycle starts 16 Adar with Chinuch 1-2")
check(days[-1]["date"] == "15 Adar" and days[-1]["type"] == "chazara",
      "15 Adar (Shushan Purim) chazara")

# 3. No learning on protected Yamim Tovim
PROTECTED = {(1,"Tishrei"),(2,"Tishrei"),(10,"Tishrei"),(15,"Tishrei"),
             (16,"Tishrei"),(22,"Tishrei"),(23,"Tishrei"),(15,"Nisan"),
             (16,"Nisan"),(21,"Nisan"),(22,"Nisan"),(6,"Sivan"),(7,"Sivan")}
bad = [e["date"] for e in days
       if (e["day"], e["month"]) in PROTECTED and e["type"] != "chazara"]
check(not bad, f"no learning on protected Yamim Tovim (violations: {bad})")
check(all(e["type"] == "chazara" for e in days
          if (e["day"], e["month"]) in {(30,"Cheshvan"),(30,"Kislev")}),
      "30 Cheshvan and 30 Kislev are chazara")

# 4. Spacing bounds: blocks of learning days between chazara days.
#    0 = forced adjacency (two-day Yom Tov); otherwise 4..9.
blocks, cur = [], 0
for e in days:
    if e["type"] == "chazara":
        blocks.append(cur); cur = 0
    else:
        cur += 1
nonzero = [b for b in blocks if b]
check(min(nonzero) >= 4 and max(nonzero) <= 9,
      f"learning blocks within 4..9 days (min {min(nonzero)}, max {max(nonzero)}, "
      f"distribution {dict(sorted(Counter(blocks).items()))})")

# 5. Review ranges cover each block exactly
seen, ok = [], True
for e in days:
    if e["type"] in ("learning", "siyum"):
        seen += e["chinuch"]
    else:
        a, b = e["review_range"]
        if seen and list(range(a, b + 1)) != seen:
            ok = False
        if seen:
            seen = []
check(ok and not seen, "every chazara review range = mitzvos since last chazara")

# 6. Real-year simulation 5787-5822 with pyluach
from pyluach import dates, hebrewcal
template = {(e["day"], e["month"]): e for e in days}
# pyluach month numbers: Nisan=1 ... Tishrei=7, Cheshvan=8, Kislev=9,
# Teves=10, Shevat=11, Adar I=12, Adar/Adar II=13
MONTH_NUM = {"Nisan":1,"Iyar":2,"Sivan":3,"Tammuz":4,"Av":5,"Elul":6,
             "Tishrei":7,"Cheshvan":8,"Kislev":9,"Teves":10,"Shevat":11,
             "Adar":12}  # non-leap Adar; leap Adar II (13) handled below
counts_by_type = {}
sim_ok = True
for year in range(5787, 5823):
    ylen = (dates.HebrewDate(year + 1, 7, 1) - dates.HebrewDate(year, 7, 1))
    leap = hebrewcal.Year(year).leap
    # cycle: 16 Adar (II) of year-1 .. 15 Adar (II) of year.
    # Simulate the Hebrew year `year` itself: 1 Tishrei..29 Elul, mapping
    # each date through template; Adar I (month 12) all chazara.
    chazara = learning = 0
    d = dates.HebrewDate(year, 7, 1)
    for _ in range(ylen):
        if leap and d.month == 12:  # Adar I
            chazara += 1
        else:
            month_name = "Adar" if d.month == 13 else \
                [k for k, v in MONTH_NUM.items() if v == d.month][0]
            e = template.get((d.day, month_name))
            if e is None:
                sim_ok = False
                print(f"  no template entry for {d.day} {month_name} {year}")
                break
            if e["type"] == "chazara":
                chazara += 1
            else:
                learning += 1
        d = d + 1
    expected_chazara = ylen - 307
    if learning != 307 or chazara != expected_chazara:
        sim_ok = False
        print(f"  {year}: len={ylen} leap={leap} learning={learning} chazara={chazara}")
    counts_by_type.setdefault(ylen, set()).add((learning, chazara))
check(sim_ok, "simulation 5787-5822: every date maps, 307 learning days every year")
for ylen in sorted(counts_by_type):
    print(f"  year length {ylen}: learning/chazara = {sorted(counts_by_type[ylen])}")
check(set(counts_by_type) == {353, 354, 355, 383, 384, 385},
      f"all six year types occur in 5787-5822 ({sorted(counts_by_type)})")

# Siyum/start dates exist every year (14/15/16 Adar II always exist: Adar=29)
check(all(len(list(hebrewcal.Month(y, 13 if hebrewcal.Year(y).leap else 12)
                   .iterdates())) == 29 for y in range(5787, 5823)),
      "Adar (II) always 29 days: 14/15/16 Adar always exist")

# 7. pyluach vs Hebcal Rosh Hashana cross-check (frozen source)
hebcal = [json.loads(l) for l in
          (HERE / "sources" / "hebcal-rosh-hashana-5787-5792.jsonl")
          .read_text().splitlines() if l.strip()]
ok = True
for h in hebcal:
    g = dates.HebrewDate(h["hy"], 7, 1).to_greg()
    if (g.year, g.month, g.day) != (h["gy"], h["gm"], h["gd"]):
        ok = False
        print(f"  RH {h['hy']}: pyluach {g} vs Hebcal {h['gy']}-{h['gm']}-{h['gd']}")
check(ok, f"pyluach Rosh Hashana matches Hebcal for {len(hebcal)} years")

print("\n" + ("ALL CHECKS PASS" if not failures else f"{len(failures)} FAILURES"))
sys.exit(1 if failures else 0)
