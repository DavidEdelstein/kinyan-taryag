# Taryag Yomi — Calendar Design v2: Fixed Hebrew-Date Map (2026-12-20)

David's direction of 2026-12-20, superseding the check-day frame of
`CALENDAR-DESIGN.md` (v1) for comparison: a **fixed date map, Kitzur Yomi
style** — the same Hebrew date carries the same mitzvos every year. 2
mitzvos/day, every day including Shabbos and Yamim Tovim (learn through,
confirmed). The ~47 slack days are **fully designated chazara days** (no
new mitzvos), distributed **evenly** (David's pick: breathing room +
catch-up). Start anchor NOT Tishrei (congested; Kitzur Yomi launches after
Simchas Torah) — candidates after Purim / after Pesach / around Shavuos,
evaluated below.

Arithmetic computed with pyluach, cross-checked against Hebcal Rosh
Hashana dates 5788–5792 (exact match, as in v1). Chazara pattern data
frozen in `scoping/sources/calendar-v2-pattern.json`.

## 1. The core arithmetic

613 mitzvos at 2/day = **307 learning days** (306 days × 2 + 1 day × 1).
The single-mitzvah day is placed **last**: Chinuch 613 alone on the siyum
day, a deliberate lighter finish. Every other day of the year is chazara:

| Year type | Days | Learning | Chazara |
|---|---|---|---|
| 353 (regular, chaser) | 353 | 307 | **46** |
| 354 (regular, kesidran) | 354 | 307 | **47** |
| 355 (regular, shalem) | 355 | 307 | **48** |
| 383 (leap, chaser) | 383 | 307 | **76** |
| 384 (leap, kesidran) | 384 | 307 | **77** |
| 385 (leap, shalem) | 385 | 307 | **78** |

No triple days, ever. No shortfall, ever. The slack that v1's Shabbos
check day consumed becomes the chazara structure itself.

**Spacing:** 47 chazara days over 354 days is one every ~7.5 days — not
every two weeks, roughly **weekly**. Concretely (template below): blocks
of 6–7 learning days, then a chazara day. Each chazara day reviews the
12–14 mitzvos since the last one — which is David's settled knowledge-
check size (~12), arrived at by calendar instead of by weekday. The
weekly check and monthly quiz live in the app layer; the calendar's
chazara days are where a learner does them, catches up, or rests.

## 2. How fixedness survives variable months — the template rule

The map is defined once, on a **template year: shalem (355 days)** —
Cheshvan 30, Kislev 30, Adar 29. Two design choices make every real year
a subset of the template, so mitzvah dates never move:

1. **30 Cheshvan and 30 Kislev are chazara days in the template.** In a
   kesidran year 30 Cheshvan doesn't exist (47 chazara); in a chaser year
   neither exists (46). Nothing is ever skipped or doubled — the absent
   dates were only ever review.
2. **Adar in the template = Adar II in a leap year; Adar I (30 days) is
   entirely chazara.** Leap chazara = 46–48 + 30 = 76–78, matching the
   table exactly.

This is the Kitzur Yomi mechanism, borrowed with one improvement (§4).

## 3. Start anchor — evaluation and recommendation

Each candidate evaluated on the same fixed map (chazara pattern rotated to
the anchor; siyum = day before the anniversary). Early content: Chinuch
1–3 are all of Bereishis (Pru Urvu, Milah, Gid Hanasheh); Chinuch 4–23
are Parshas Bo — the Pesach mitzvos; Chinuch 25–41 are Yisro, the Aseres
Hadibros.

| Anchor | Siyum | Pesach mitzvos (Ch. 4–23) learned | Yisro (Ch. 25–41) | Notes |
|---|---|---|---|---|
| **16 Adar** (after Purim) | **14 Adar, Purim** (613 alone); 15 Adar chazara | 17–29 Adar — **as Pesach preparation** | 1–10 Nisan | Launch in a quiet window; siyum on Purim; leap-year Adar I = grand review right before siyum |
| 1 Nisan | 29 Adar | 2–14 Nisan — preparation, tighter | 15–24 Nisan (over Pesach) | Clean Rosh Chodesh start; siyum eve of Nisan, no festival tie |
| 23 Nisan (Isru Chag) | 22 Nisan (Acharon shel Pesach, diaspora) | 24 Nisan–6 Iyar — right after Pesach, fresh | 7–16 Iyar | Thematic (nation→Torah, toward Shavuos) but siyum lands on Yom Tov in the diaspora |
| 1 Iyar | 30 Nisan | 2–14 Iyar | 15–24 Iyar | Clean date, Omer-season start; siyum on Rosh Chodesh Iyar, weak tie |
| 3 Sivan (hagbalah) | 2 Sivan | 4–16 Sivan | 17–26 Sivan | Shavuos itself carries Chinuch 7–8 (Pesach meat) — content/season mismatch at the launch moment |
| 8 Sivan (Isru Chag) | 7 Sivan (2nd day Shavuos, diaspora) | 9–21 Sivan | 22 Sivan–1 Tammuz | Siyum on Yom Tov (diaspora); Pesach content two months after Pesach |

**Recommendation: 16 Adar → Purim.** It is the only anchor where every
element rhymes: launch the day after Shushan Purim in a genuinely quiet
window (no competing Yomi launches there — Kitzur owns Tishrei, Mishnah
Yomi is mid-cycle); the Pesach mitzvos arrive immediately, learned *as*
preparation in the weeks before Pesach, exactly David's instinct; Yisro
and the Aseres Hadibros land in early Nisan; in leap years the Adar I
chazara month falls at the cycle's end as a grand review before the
siyum; and the siyum itself — Chinuch 613 alone on Purim, chazara/
celebration on Shushan Purim, new cycle next morning — is a festival
ending a program can be remembered by. Headline: **"From Purim to Purim:
all 613."** (In leap years: 16 Adar II start, Purim of Adar II siyum.)

Seasonal landmarks inside the 16-Adar cycle (fixed every year): 15 Nisan
(Pesach) and 1 Tishrei (Rosh Hashana) fall on chazara days in this
pattern; Yom Kippur carries Chinuch 347–348, Sukkos 357–358, Chanukah
477–478, Shavuos 137–138. Learning through Yamim Tovim is assumed
throughout, per David's confirmation; the two chazara coincidences are
pattern artifacts, adjustable if David wants specific dates protected.

## 4. Kitzur Yomi rules — what was borrowed, what was improved

Researched from the published Kitzur Shulchan Aruch Yomi schedule
(dafyomi.co.uk/kitzur-yomi, 5787 leap-year calendar, fetched 2026-12-20)
and Hebcal's learning-schedule documentation
(hebcal.github.io/api/learning, kitzurShulchanAruch):

- **Fixed Hebrew-date map, learning on Shabbos and Yamim Tovim** — the
  enabling condition for fixedness (v1 §1). Borrowed as-is.
- **Festival-season jumps:** Kitzur interrupts its sequence before each
  festival to learn that festival's halachos, then returns. **Not
  borrowed** — Taryag Yomi's spine is Chinuch order; the 16-Adar anchor
  achieves the one seasonal alignment that matters (Pesach mitzvos
  before Pesach) without breaking sequence.
- **Leap year:** the dafyomi schedule gives all of Adar I to review
  (5787: 1 Adar I restarts at siman 5 as "Adar I review"), resuming the
  regular sequence in Adar II. Borrowed as-is. (Hebcal's implementation
  instead treats Adar II as the replacement-track month — conventions
  differ; dafyomi's matches David's chazara instinct and is the one
  adopted here.)
- **Variable dates:** Hebcal's table has **no entry for 30 Cheshvan**
  (and none for 30 Adar I) — the schedule simply has nothing assigned
  there. Our template generalizes this: both 30 Cheshvan *and* 30 Kislev
  are designated chazara, so chaser years lose only review days, never
  content. This is the one place v2 is cleaner than the model.
- Kitzur's cycle starts 24 Tishrei (Isru Chag) with siman 1 — precisely
  the congested launch David wants to avoid; another reason for Adar.

## 5. The chazara pattern, concretely

Template (shalem) chazara dates for the 16-Adar anchor — 48 dates, gaps
of 6 learning days (×29) and 7 (×19), i.e. review blocks of 12–14
mitzvos:

22, 29 Adar · 8, 15, 23, 30 Nisan · 7, 15, 22, 29 Iyar · 8, 15, 23, 30
Sivan · 7, 15, 22 Tammuz · 1, 8, 15, 23, 30 Av · 8, 15, 22 Elul · 1, 8,
16, 23, 30 Tishrei · 8, 15, 23, 30 Cheshvan · 7, 15, 22, 30 Kislev ·
7, 14, 22, 29 Teves · 8, 15, 22, 30 Shevat · 7, 15 Adar. (Plus all of
Adar I in leap years. In kesidran/chaser years the 30 Cheshvan / 30
Kislev entries simply don't occur.)

Sample first month (16 Adar anchor):

| Date | Learning |
|---|---|
| 16 Adar | Chinuch 1–2 (Pru Urvu, Milah) |
| 17 Adar | Chinuch 3–4 (Gid Hanasheh, Kiddush Hachodesh) |
| 18–21 Adar | Chinuch 5–12 (Korban Pesach, chametz, matzah) |
| 22 Adar | **Chazara** (Chinuch 1–12) |
| 23–28 Adar | Chinuch 13–24 (rest of Bo, Beshalach) |
| 29 Adar | **Chazara** (Chinuch 13–24) |
| 1–7 Nisan | Chinuch 25–38 (Yisro — Aseres Hadibros) |
| 8 Nisan | **Chazara** |
| 9–14 Nisan | Chinuch 39–50 |
| 15 Nisan | **Chazara** (Pesach) |

## 6. v1 (check-day) vs v2 (fixed map), concretely

| | v1: Shabbos check day | v2: fixed date map |
|---|---|---|
| Fixedness | Fixed start/end + generating rule; date→mitzvah shifts yearly | **Same date = same mitzvos, every year, forever** |
| Shabbos | No new learning; check over 12 | New learning (2 mitzvos); check in app |
| Triple days | 3–9/year, short-mitzvah slate needed | **None** |
| Chazara | Shabbos weekly + Adar I leap pause | ~47 dated chazara days (~weekly) + Adar I leap month |
| Weekly check | Baked into calendar (Shabbos) | App layer; chazara days are its natural home |
| Anchor | 1 Tishrei → 29 Elul (congested launch) | 16 Adar → Purim (quiet launch, Pesach prep) |
| Headline | "613 in a Hebrew year" | "From Purim to Purim: all 613" |
| Wider-audience tax | Review day imposed weekly | Calendar breathes; review offered, not imposed |
| Booklet | Dated calendar regenerated yearly | **One perpetual calendar, printed once** |

The last row matters for David's booklet future-state: a fixed map means
the printed calendar never expires.

## Recommendation

Adopt v2 with the **16 Adar anchor**: fixed map on the shalem template,
30 Cheshvan/30 Kislev as chazara, Adar I as chazara month, Chinuch 613
alone on Purim, weekly check/monthly quiz in the app. Open for David:
anchor confirmation (16 Adar vs 1 Nisan vs 1 Iyar), whether specific
Yamim Tovim should be protected as chazara by pattern adjustment, and
what the Adar I review month contains (full-cycle review vs final-third
review before siyum).
