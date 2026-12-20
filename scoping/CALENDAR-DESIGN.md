# Taryag Yomi — Calendar Design (2026-12-20)

Research for David's calendar decisions of 2026-12-20: 6 learning days/week,
Shabbos = knowledge-check/review day, 2 mitzvos/day, Chinuch/parsha order,
calendar exact and fixed (same start/end every cycle, no moving window),
regular-year gap closed by a handful of three-mitzvah days using short mitzvos.

All date arithmetic computed with pyluach (Hebrew calendar algorithm) and
cross-checked against Hebcal Rosh Hashana dates 5788–5792 (exact match:
5788 = Sat Oct 2 2027; 5789 = Thu Sep 21 2028; 5790 = Mon Sep 10 2029;
5791 = Sat Sep 28 2030; 5792 = Thu Sep 18 2031). Year-type ranges computed
over 5785–5824. Candidate data frozen in `scoping/sources/`
(`chinuch-siman-wordcounts.json`, `calendar-triple-candidates.json`).

## 1. What "fixed" can and cannot mean — read this first

A literally fixed Hebrew-date → mitzvah map (the Kitzur Yomi model: "on
14 Cheshvan you always learn X") is **impossible** under David's settled
rhythm, for a structural reason: Shabbos falls on different Hebrew dates
every year, and year length varies (353–355, leap 383–385). If Shabbos
carries no new learning, the mitzvah assigned to a given Hebrew date must
shift from year to year. Kitzur Yomi achieves a fixed date map only because
it learns new material on Shabbos too.

What **can** be fixed exactly, and what this design fixes:

- **Start date and end date** — same Hebrew dates every cycle.
- **The weekly rhythm** — 2/day × 6 days, Shabbos check over 12.
- **Triple-day positions by Chinuch number** — the same mitzvos are always
  the third mitzvah of a triple day, every year.
- **The rule** that generates each year's dated calendar from its keviut
  (year type). The dated calendar is published per year; the rule never
  changes. A learner always knows: we start on this date, we finish by
  this date, this is the pace, these are the triple days.

That is the strongest form of "exact, no moving window" compatible with a
Shabbos check day. If David wants the Kitzur-style fixed date map instead,
the price is new learning on Shabbos (check then covers 14, not 12) —
flagged as his call, not assumed.

## 2. Recommended frame: 1 Tishrei → 29 Elul

**Start 1 Tishrei, finish by 29 Elul** — the whole Taryag inside one Hebrew
year, headline intact. Learning on every non-Shabbos day (Yamim Tovim
included, §5); Shabbos = check/review. Edge cases: when 1 Tishrei or
29 Elul falls on Shabbos, that day is a check day and learning starts/ends
on the adjacent weekday — the anchor dates don't move.

Why not start after the Yamim Tovim (e.g. 23 Tishrei → 22 Tishrei)? The
arithmetic is identical (any full-year span has the same day counts), but
the cycle then ends on Shemini Atzeres, straddles Rosh Hashana mid-cycle,
and loses the "613 in a Hebrew year" promise. Starting 1 Tishrei also
means the siyum lands in Elul, right before Rosh Hashana — a natural
moment. The cost: new learning on Rosh Hashana/Yom Kippur/Sukkos in the
opening weeks (mitzvos 1–~20, Bereishis–Bo). Mishnah Yomi and Kitzur Yomi
both learn through the Yamim Tovim; this design assumes the same (§5).

## 3. Arithmetic by year type

613 mitzvos at 2/day needs 307 learning days (306×2 + 1), or fewer with
triple days: each triple day covers one extra mitzvah.

| Year length | Shabbosos | Learning days | Triple days needed |
|---|---|---|---|
| 353 (regular, deficient) | 50–51 | 302–303 | **7–9** |
| 354 (regular) | 50–51 | 303–304 | **5–7** |
| 355 (regular, full) | 50–51 | 304–305 | **3–5** |
| 383–385 (leap) | 54–55 | 328–330 | 0, with **21–23 surplus learning days** |

Refinement of the earlier note: the regular-year shortfall is **3–9
mitzvos, not only 5–7** — 5–7 was the 5788/5789 case. A 353-day year with
51 Shabbosos (e.g. 5808) needs 9 triple days; a 355-day year with
50 Shabbosos (e.g. 5800) needs only 3. Either way it stays a handful:
roughly one triple day every 6–17 weeks.

**Leap years — the Adar I solution.** Pause new learning for Adar I
(25–26 non-Shabbos days) and give it to structured chazara of the
Tishrei–Shevat material, resuming 1 Adar II. The remaining learning days
(303–305) then need **the same 3–9 triple days as a regular year** —
verified across leap years 5787–5822. One rhythm, one set of triple-day
positions, every year type. This is the Kitzur Yomi Adar-review pattern,
and it turns the leap surplus into the program's biggest chazara block
instead of a scheduling problem. (Alternative: spread the surplus as
end-of-sefer chazara days — Bereishis/Shemos/Vayikra/Bamidbar/Devarim
boundaries — but that breaks the fixed triple positions and the pause is
cleaner. Shabbos checks already give weekly review; monthly quizzes give
the larger grain.)

## 4. Triple-day candidates — slate for David to pick

A triple day is 3 **consecutive** Chinuch numbers, so the right measure is
the combined length of 3 consecutive simanim, not single short mitzvos.
Measured on the frozen Chinuch text (`step1/sources/sefer-hachinuch.json`,
Hebrew, nikud stripped): siman length median 297 words; a typical
3-siman day totals ~1,039 words. The slate below picks the shortest
3-consecutive run in each of 20 equal windows across the 613, so triple
days can sit wherever the calendar needs them. Full data:
`scoping/sources/calendar-triple-candidates.json`.

| Chinuch | Parsha | 3-siman words | The three mitzvos |
|---|---|---|---|
| 8–10 | Bo | 381 | Not leaving Pesach meat · disposing of chametz · eating matzah |
| 44–46 | Mishpatim | 376 | Redemption of amah ivriyah · not selling her · not reducing sha'ar/kesus/onah |
| 79–81 | Mishpatim | 498 | No mercy to poor in judgment · unloading burden · not tipping judgment |
| 108–110 | Ki Sisa | 511 | Not anointing a zar · not compounding shemen hamishcha · not compounding ketores |
| 133–135 | Tzav | 445 | Not extinguishing altar fire · eating shirayim · not making shirayim chametz |
| 179–181 | Metzora | 464 | Korban zav · tumas shichvas zera · tumas niddah |
| 197–199 | Acharei Mos | 278 | Arayos: father's sister · mother's sister · father's brother |
| 218–220 | Kedoshim | 266 | Leket · not taking fallen sheaves · pe'as hakerem |
| 254–256 | Kedoshim | 664 | Mora Mikdash · ov · yidoni |
| 288–290 | Emor | 215 | Not sprinkling blood of ba'al mum · not slaughtering it · not burning its eimurim |
| 314–316 | Emor | 198 | Musaf Yom Kippur · no melacha 10 Tishrei · no eating/drinking Yom Kippur |
| 344–346 | Behar | 850 | Eved ivri: no demeaning work · no auction-stone sale · no avodas parech |
| 369–371 | Nasso | 124 | Nazir: fresh grapes · raisins · grape seeds — shortest triple in the sefer |
| 402–404 | Pinchas | 487 | Musaf Shabbos · musaf Rosh Chodesh · musaf Shavuos |
| 458–460 | Re'eh | 205 | Meisis: not sparing hatred · not saving him · not advocating for him |
| 474–476 | Re'eh | 442 | Ma'aser ani · not claiming shemitah-cancelled debt · pressing the nochri |
| 513–515 | Shoftim | 340 | Ov · yidoni · doresh el hameisim |
| 539–541 | Ki Seitzei | 245 | Not hiding from lost item · not leaving fallen animal · loading it |
| 567–569 | Ki Seitzei | 485 | Yased (spike) · not returning fled slave · not oppressing him |
| 590–592 | Ki Seitzei | 523 | Not swaying ger/yasom judgment · not taking widow's garment · shikcha |

Notes for picking: the strongest candidates (under ~300 words for three
mitzvos — lighter than one average siman) are 369–371, 314–316, 458–460,
288–290, 539–541, 218–220, 197–199. Two windows have no genuinely short
run (254–256 at 664 words; 344–346 at 850) — if a triple must sit in
those stretches, it will be a fuller day, or the triple positions can
cluster in the lighter stretches instead of spreading evenly. Siman
length is a proxy: final picks should also weigh be'ur complexity (e.g.
314–316 is short but Yom Kippur dinim may want room; 369–371 nazir grapes
is short and simple). David picks; this is a slate, not a decision.

## 5. Yamim Tovim

**Assumption: new learning on Yamim Tovim**, as in Mishnah Yomi and Kitzur
Yomi. This is load-bearing: there are 8–12 non-Shabbos Yom Tov days a year
(diaspora count), and skipping them raises the regular-year requirement
from 3–9 triple days to **23–31** — no longer a handful, and the weekly
check rhythm breaks around every chag. If David prefers no new learning
on Yamim Tovim, the honest alternatives are ~4 triple days a month or a
longer cycle; the design above does not survive that change unchanged.

## 6. Option B: twice a year — honest costs

David's "twice a year, every six months" framing, checked:

- A Hebrew half-year (1 Tishrei → 1 Nisan, or 1 Nisan → 1 Tishrei) is
  177–178 days in a regular year — remarkably even — giving ~152 learning
  days per half. 613 ÷ 152 ≈ **4.03 mitzvos/day**: 4/day flat still falls
  ~5 short per half, so a few 5-mitzvah days too.
- The weekly knowledge check becomes **24 mitzvos**, double David's settled
  12 — or checks move to twice a week, breaking the Shabbos-check rhythm.
- Daily load doubles: the ≤10-minute unit becomes ~20 minutes. That is a
  different program for a different learner.
- Leap years break the fixed six-month shape: the Tishrei→Nisan half
  stretches to 206–208 days (Adar I), so either cycle 1 runs long, Adar I
  becomes chazara (then the halves are uneven by design), or the second
  cycle starts off-date. A fixed six-month cycle is possible only with
  the Adar I pause absorbing the difference.
- What it buys: two completions a year, faster bekius, a natural
  "second cycle" intensity.

**Recommendation:** annual cycle as the program's baseline promise
(2/day, 12/check, ≤10 min — all David's settled numbers survive), and
twice-yearly held as the **year-two track** for learners on their second
pass, at 4/day with 24-checks or twice-weekly 12-checks. That matches how
David himself framed it earlier ("year one to know them, year two to own
them") and doesn't force the launch program to carry double load.

## Summary of recommendations

1. **1 Tishrei → 29 Elul**, learning every non-Shabbos day incl. Yamim
   Tovim, Shabbos check over 12.
2. **3–9 triple days/year** at fixed Chinuch-number positions chosen from
   the slate in §4 (David picks).
3. **Leap years: Adar I = chazara pause**, same rhythm and triple
   positions as regular years.
4. **Twice-yearly = year-two track**, not the baseline.
5. Open for David: fixed-date-map vs fixed-rule (§1), Yom Tov learning
   (§5), triple picks (§4).
