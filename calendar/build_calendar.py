#!/usr/bin/env python3
"""Taryag Yomi perpetual calendar generator.

Rules (David, 2026-12-20; see scoping/CALENDAR-DESIGN-v2.md):
- Cycle starts 16 Adar; siyum Chinuch 613 alone on Purim (14 Adar);
  Shushan Purim (15 Adar) chazara/celebration. Fixed Hebrew-date map.
- 2 mitzvos/day in Chinuch order, every day incl. Shabbos/Yamim Tovim;
  307 learning days (306x2 + 613 alone).
- Chazara days: no new mitzvos, evenly distributed (~weekly).
- Yom Tov protection: major Yamim Tovim (diaspora two-day) are chazara.
- Template shalem year (355): 30 Cheshvan + 30 Kislev are chazara;
  template Adar = Adar II; leap-year Adar I entirely grand chazara.

Chazara placement is derived by deterministic constrained optimization
(dynamic programming): hard constraints = protected Yamim Tovim,
30 Cheshvan, 30 Kislev, 15 Adar are chazara; 16 Adar and 14 Adar are
learning; exactly 48 chazara days in template. Objective: minimize
sum of squared deviation of learning-block lengths from the ideal
307/48, with heavy penalty for blocks >8 or (unforced) <4.
No hand-placed dates.
"""
import json, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

# Template cycle in order, starting 16 Adar. (month, first, last)
TEMPLATE_MONTHS = [
    ("Adar", 16, 29), ("Nisan", 1, 30), ("Iyar", 1, 29), ("Sivan", 1, 30),
    ("Tammuz", 1, 29), ("Av", 1, 30), ("Elul", 1, 29), ("Tishrei", 1, 30),
    ("Cheshvan", 1, 30), ("Kislev", 1, 30), ("Teves", 1, 29),
    ("Shevat", 1, 30), ("Adar", 1, 15),
]
PROTECTED = {
    (1, "Tishrei"): "Rosh Hashana I", (2, "Tishrei"): "Rosh Hashana II",
    (10, "Tishrei"): "Yom Kippur",
    (15, "Tishrei"): "Sukkos I", (16, "Tishrei"): "Sukkos II",
    (22, "Tishrei"): "Shemini Atzeres", (23, "Tishrei"): "Simchas Torah",
    (15, "Nisan"): "Pesach I", (16, "Nisan"): "Pesach II",
    (21, "Nisan"): "Pesach VII", (22, "Nisan"): "Pesach VIII",
    (6, "Sivan"): "Shavuos I", (7, "Sivan"): "Shavuos II",
}
MUST_CHAZARA_EXTRA = {(30, "Cheshvan"), (30, "Kislev"), (15, "Adar")}
MUST_LEARNING = {(16, "Adar"), (14, "Adar")}
N_CHAZARA = 48


def template_days():
    days = []
    for month, first, last in TEMPLATE_MONTHS:
        for d in range(first, last + 1):
            days.append((d, month))
    assert len(days) == 355, len(days)
    return days


def place_chazara(days):
    n = len(days)
    must_c = {i for i, d in enumerate(days)
              if d in PROTECTED or d in MUST_CHAZARA_EXTRA}
    must_l = {i for i, d in enumerate(days) if d in MUST_LEARNING}
    v2 = json.loads((ROOT / "scoping" / "sources" /
                     "calendar-v2-pattern.json").read_text())
    v2_idx = {i for i, d in enumerate(days)
              if f"{d[0]} {d[1]}" in set(v2["chazara_dates"])}
    ideal = 307 / N_CHAZARA

    def block_cost(b):
        c = (b - ideal) ** 2
        if b > 7:
            c += 50 * (b - 7) ** 2
        if 0 < b < 5:
            c += 10 * (5 - b) ** 2
        return c

    # DP over (position, chazara placed, last chazara position or -1 sentinel
    # encoded via prev). State: index i = next day to decide is i, k chazara
    # placed, last = position of last chazara (-1 = none, block counts from 0).
    from functools import lru_cache
    sys.setrecursionlimit(10000)

    @lru_cache(maxsize=None)
    def dp(i, k, last):
        if i == n:
            if k != N_CHAZARA:
                return (float("inf"), None)
            # trailing block after last chazara (should be 0: last day chazara)
            return (block_cost(n - 1 - last) if last < n - 1 else 0.0, ())
        # prune: enough days left for remaining chazara
        if N_CHAZARA - k > n - i:
            return (float("inf"), None)
        best = (float("inf"), None)
        # option: chazara at i
        if i not in must_l and k < N_CHAZARA:
            block = i - last - 1
            sub_cost, sub = dp(i + 1, k + 1, i)
            if sub is not None:
                total = block_cost(block) + sub_cost + (0 if i in v2_idx else 0.5)
                if total < best[0]:
                    best = (total, (i,) + sub)
        # option: learning at i
        if i not in must_c:
            sub_cost, sub = dp(i + 1, k, last)
            if sub is not None and sub_cost < best[0]:
                best = (sub_cost, sub)
        return best

    cost, chosen = dp(0, 0, -1)
    assert chosen is not None and len(chosen) == N_CHAZARA, (cost, chosen)
    return set(chosen), cost


def parsha_map():
    """Chinuch number -> parsha (English), parsed from the verified list."""
    text = (ROOT / "lists" / "list-chinuch-by-parsha.md").read_text()
    mapping, current = {}, None
    for line in text.splitlines():
        m = re.match(r"### Parshas .*?\(([^)]+)\)", line)
        if m:
            current = m.group(1)
            continue
        m = re.match(r"- \*\*Chinuch (\d+)\*\*", line)
        if m and current:
            mapping[int(m.group(1))] = current
    assert sorted(mapping) == list(range(1, 614)), \
        f"parsha map covers {len(mapping)} mitzvos"
    return mapping


def build():
    days = template_days()
    chazara_idx, cost = place_chazara(days)
    parsha = parsha_map()

    entries, next_mitzvah, last_review_end = [], 1, 0
    review_start = 1
    for i, (d, month) in enumerate(days):
        date = f"{d} {month}"
        if i in chazara_idx:
            end = next_mitzvah - 1
            entries.append({
                "date": date, "day": d, "month": month, "type": "chazara",
                "chinuch": [],
                "review_range": [review_start, end] if end >= review_start
                                else [last_review_end[0], last_review_end[1]],
                "yom_tov": PROTECTED.get((d, month)),
            })
            if end >= review_start:
                last_review_end = (review_start, end)
            review_start = next_mitzvah
        elif (d, month) == (14, "Adar"):
            entries.append({
                "date": date, "day": d, "month": month, "type": "siyum",
                "chinuch": [613], "parsha": [parsha[613]],
                "yom_tov": "Purim",
            })
            next_mitzvah = 614
        else:
            pair = [next_mitzvah, next_mitzvah + 1]
            entries.append({
                "date": date, "day": d, "month": month, "type": "learning",
                "chinuch": pair,
                "parsha": sorted({parsha[pair[0]], parsha[pair[1]]},
                                 key=lambda p: [parsha[pair[0]],
                                                parsha[pair[1]]].index(p)),
                "yom_tov": PROTECTED.get((d, month)),
            })
            next_mitzvah += 2
    assert next_mitzvah == 614, next_mitzvah

    # Shifts vs the v2 design pattern (documented, derived)
    v2 = json.loads((ROOT / "scoping" / "sources" /
                     "calendar-v2-pattern.json").read_text())
    v2_chazara = set(v2["chazara_dates"])
    new_chazara = {e["date"] for e in entries if e["type"] == "chazara"}
    shifts = {
        "chazara_added_for_yom_tov_protection":
            sorted(new_chazara - v2_chazara,
                   key=lambda s: [e["date"] for e in entries].index(s)),
        "chazara_moved_from_v2_pattern":
            sorted(v2_chazara - new_chazara,
                   key=lambda s: [e["date"] for e in entries].index(s)
                   if s in [e["date"] for e in entries] else 999),
    }

    calendar = {
        "meta": {
            "program": "Taryag Yomi",
            "headline": "From Purim to Purim: all 613",
            "anchor": "Cycle starts 16 Adar (16 Adar II in leap years); "
                      "siyum Chinuch 613 alone on Purim (14 Adar); "
                      "Shushan Purim (15 Adar) chazara/celebration.",
            "template": "shalem year, 355 days; 30 Cheshvan and 30 Kislev "
                        "are chazara days (absent in shorter years, losing "
                        "only review); template Adar = Adar II; leap-year "
                        "Adar I entirely grand chazara, resume 1 Adar II.",
            "learning_days": 307,
            "chazara_days_template": N_CHAZARA,
            "placement": "Deterministic constrained optimization (see "
                         "build_calendar.py); hard constraints: protected "
                         "Yamim Tovim, 30 Cheshvan, 30 Kislev, 15 Adar "
                         "chazara; 16 Adar, 14 Adar learning.",
            "optimization_cost": cost,
            "shifts_vs_v2_pattern": shifts,
            "decided": "David, 2026-12-20",
        },
        "days": entries,
    }
    (HERE / "taryag-yomi-calendar.json").write_text(
        json.dumps(calendar, indent=1, ensure_ascii=False) + "\n")
    write_markdown(calendar)
    return calendar


def write_markdown(cal):
    lines = [
        "# Taryag Yomi — Perpetual Calendar",
        "",
        "**From Purim to Purim: all 613.**",
        "",
        "## The rules",
        "",
        "- The cycle starts **16 Adar** (16 Adar II in a leap year) and "
        "finishes with **Chinuch 613 alone on Purim (14 Adar)**; Shushan "
        "Purim (15 Adar) is chazara and celebration. The next cycle begins "
        "the following morning.",
        "- **2 mitzvos a day** in Sefer HaChinuch order, every day including "
        "Shabbos and Yamim Tovim — 307 learning days.",
        "- **Chazara days** carry no new mitzvos: review the range shown, "
        "catch up, or rest. About one a week.",
        "- **Major Yamim Tovim are chazara days** (diaspora two-day): Rosh "
        "Hashana, Yom Kippur, Sukkos, Shemini Atzeres/Simchas Torah, Pesach, "
        "Shavuos.",
        "- The map is **fixed**: the same Hebrew date carries the same "
        "mitzvos every year. In shorter years 30 Cheshvan and/or 30 Kislev "
        "simply do not occur — both are chazara days, so only review is "
        "lost, never content. In a leap year, **Adar I is entirely grand "
        "chazara** and learning resumes 1 Adar II (Adar below = Adar II).",
        "",
    ]
    # Month sections in cycle order
    order = []
    for e in cal["days"]:
        key = e["month"]
        if not order or order[-1] != key:
            order.append(key)
    seen = {}
    for idx, month in enumerate(order):
        label = month
        if month == "Adar":
            label = "Adar (cycle opens 16 Adar)" if idx == 0 else \
                "Adar (cycle closes; Adar II in leap years)"
        lines += [f"## {label}", "",
                  "| Date | Learning | Parsha | Notes |",
                  "|---|---|---|---|"]
        # entries for this occurrence: slice by position
        start = sum(1 for e in cal["days"][:0])
        occ = [e for i, e in enumerate(cal["days"])
               if e["month"] == month and
               (idx == 0) == (i < 14 if month == "Adar" else True)]
        if month != "Adar":
            occ = [e for e in cal["days"] if e["month"] == month]
        for e in occ:
            if e["type"] == "chazara":
                a, b = e["review_range"]
                learn = f"**Chazara** (review Chinuch {a}–{b})"
                par = "—"
            elif e["type"] == "siyum":
                learn = "**Chinuch 613 — Siyum**"
                par = ", ".join(e["parsha"])
            else:
                learn = f"Chinuch {e['chinuch'][0]}–{e['chinuch'][1]}"
                par = ", ".join(e["parsha"])
            note = e.get("yom_tov") or ""
            lines.append(f"| {e['date']} | {learn} | {par} | {note} |")
        lines.append("")
    (HERE / "TARYAG-YOMI-CALENDAR.md").write_text("\n".join(lines))


if __name__ == "__main__":
    cal = build()
    ch = [e for e in cal["days"] if e["type"] == "chazara"]
    print(f"template days={len(cal['days'])} chazara={len(ch)} "
          f"learning={len(cal['days']) - len(ch)}")
    print("shifts:", json.dumps(cal["meta"]["shifts_vs_v2_pattern"]))
