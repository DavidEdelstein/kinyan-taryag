# Kinyan Taryag

Knowing all 613 mitzvos — and building **Taryag Yomi**, a daily learning
program that takes a person through the entire Taryag in one Hebrew year,
two mitzvos a day.

## Why

The basis is *tishmaru* — guarding the mitzvos. The SMaG's hakdamah reads
"u'shmartem es mitzvosai" as knowing the mitzvos in the heart: an obligation
to know every mitzvah, including ones that do not apply to a person today.
The goal of this project is that a person should actually know all 613 —
almost to the point of self-testing: "What are the 613 mitzvos?" and go
through them. Layered on top of bare knowing: which parsha each mitzvah is
in, its pasuk, the Rambam's delineation reasoning, and the counters'
arguments among the Rishonim.

## The program and the app

- **Program first, app as bolster — and the app is not "the Taryag Yomi
  app."** Taryag Yomi is a standalone program with a life of its own, the
  way Mishnah Yomi runs without a designated app. The Kinyan Taryag app
  began as an informational Matrix/reference tool and remains that, with
  elements that help Taryag Yomi learners (daily unit, chazara, knowledge
  checks). The program stands without the app; the app bolsters it.
- **Calendar anchor: 16 Adar → Purim — "From Purim to Purim: all 613."**
  Fixed Hebrew-date map (same date = same mitzvos every year), 2/day
  every day including Shabbos and Yamim Tovim, ~47 evenly distributed
  chazara days with no new mitzvos, no triple days. Purim is itself a
  kabbalas haTorah (*hadar kibluha bimei Achashverosh*, Shabbos 88a);
  the Pesach mitzvos arrive in Adar as Pesach preparation. Leap years:
  Adar I is a grand chazara month, learning resumes 1 Adar II to the
  siyum on Purim. See `calendar/`.
- **Spine: Sefer HaChinuch / parsha order** — the most accessible sefer,
  following the Torah's own rhythm. The Rambam's structure is layered in
  daily via his number and Yad HaChazaka placement on every unit.
- **Daily unit** (templated on Kitzur Sefer HaChinuch, Rabbi Asher
  Wasserman): title (Hebrew + English) → pasuk (Hebrew + English) →
  orientation block (Rambam number, Yad placement, English synopsis) →
  be'ur hamitzvah → mi-sharshei hamitzvah → counters' note where a real
  divergence exists. Bilingual, Hebrew primary; audience is
  regularly-learned people who read Hebrew but appreciate English ease.
  Our own words, backed by the Chinuch text. See
  `scoping/DAILY-UNIT-MOCK-v3.md`.
- **Retention ladder:** chazara days built into the calendar (~weekly,
  reviewing the block since the last chazara day); weekly knowledge check
  and monthly multiple-choice quiz in the app layer, as is the per-mitzvah
  self-test. Offered, never mandatory.
- No established public Taryag Yomi exists today; see
  `scoping/EXISTING-PROGRAMS.md` for the survey.

## Current state (2026-12-20)

- **Verified dataset, canonical v4** (`step1/data/mitzvot-canonical-v4.json`):
  613 records (248 aseh + 365 lo saaseh), each with Sefer HaMitzvos number,
  Chinuch number, pasuk, and Yad HaChazaka placement. **1,881 literal
  evidence checks, 0 failures.** Chinuch coverage 612/613 — exactly one
  genuine counting difference exists (Chinuch 487 has no Rambam
  counterpart; Rambam lo saaseh 148 is the mitzvah the Chinuch omitted),
  recorded in `step1/data/divergences.json`.
- **Mesechtos mapping re-verified** (`step2/`): every entry checked against
  the canonical dataset; 336 atomic pairs, 0 failures.
- **Four standalone lists** (`lists/`): Chinuch by parsha, Yad HaChazaka,
  Sefer HaMitzvos, and a Shorashim guide — generated from the dataset,
  verifier-checked.
- **Foundation documents** (`files/`): the introductory shiur transcript,
  the roots-and-branches thesis (Maalos HaTorah), and the Hirsch/Horeb
  study. Alternate-numbering research in `editions/`.
- **Program calendar built and verified** (`calendar/`): deterministic
  generator, machine-readable perpetual calendar, human-readable
  month-by-month calendar, independent verifier (all 613 exactly once,
  307 learning days, siyum on Purim, simulated across real years
  5787–5822, every year type). One spacing question remains open with
  David (see Open decisions) — the calendar is not presented as locked
  until he rules on it.
- **Matrix layers decided:** Hirsch/Horeb as categorical overlay;
  the Chofetz Chaim's Sefer HaMitzvos HaKotzer (271 applicable-today
  mitzvos) included as an in/out Matrix/app layer — research in
  `scoping/SEFER-HAMITZVOS-HAKOTZER.md`. Kahan's *The Taryag Mitzvos*
  assessed as a parallel popular work, not material
  (`scoping/TARYAG-MITZVOS-KAHAN.md`).
- **Next:** daily-unit production and the app. Launch anchor 16 Adar II
  5787 (~March 2027); the leap year gives extra runway.

## Accuracy rules

Torah information here is held to a verification standard:

- **Frozen primary sources.** Every source text is captured once, stored
  under `sources/` with provenance, and never edited. "Verified" means
  verified against those named frozen editions.
- **Evidence checks, not trust.** Dataset fields carry verbatim evidence
  quotes that scripts check literally against the frozen sources. Totals
  must tie out (248 + 365 = 613; all 14 sefarim and 83 hilchos groups
  match the Rambam's Hakdamah). Discrepancies are flagged, never smoothed;
  uncertain is marked uncertain.
- **No overwriting.** Each dataset version (v1 → v2 → v3 → v4) preserves
  its predecessor byte-untouched. Corrections arrive as new versions with
  an applied-changes report.
- **Be'ur rule.** Each daily unit's explanation answers three fixed
  questions — what is commanded, who/when it applies, how it is fulfilled
  (headline dinim only) — in 2–4 lines, and every claim is backed by the
  actual text of the Chinuch itself. No gap-filling, no invented dinim.
- **Conventions.** Ashkenazi transliteration (Shabbos, final tav "s"); the
  five books are always Bereishis, Shemos, Vayikra, Bamidbar, Devarim in
  reader-facing text; no archaic -th forms outside verbatim quotes.

## Repository layout

| Path | Contents |
|---|---|
| `step1/` | Canonical dataset build: frozen `sources/`, `data/` (v1–v4 + divergences), builders, `qa/` verifiers, reports, cross-check |
| `step2/` | Mesechtos ↔ Taryag mapping, re-verified against the dataset |
| `lists/` | The four standalone lists + their builders and verifier |
| `editions/` | Alternate-numbering research (aseh 17/18, lo saaseh 148/149) |
| `hirsch/` | Frozen sources for the Hirsch/Horeb foundation document |
| `files/` | Foundation documents (shiur, thesis, Hirsch/Horeb) |
| `calendar/` | Taryag Yomi perpetual calendar: generator, JSON, readable calendar, verifier |
| `scoping/` | Program scoping: existing-programs survey, daily-unit mocks, calendar designs, HaKotzer/Kahan research |
| `docs/` | Project history log |

## Running the verifiers

Python 3, no dependencies. One setup step first — two oversize frozen
sources (the ~57 MB Sefaria link graph and the ~6 MB Sefer HaChinuch
text) are stored split under `step1/sources/links-parts/` and
`step1/sources/chinuch-parts/`; merge them once after cloning:

```bash
python3 step1/sources/join_links.py
python3 step1/qa/verify_v4.py        # canonical dataset: 1,881 evidence checks
python3 lists/verify_lists.py        # the four lists vs the dataset
python3 step2/verify_mapping.py      # mesechtos mapping vs the dataset
python3 calendar/verify_calendar.py  # perpetual calendar (needs pyluach)
```

Each prints PASS/FAIL with counts. A change that breaks a verifier does
not ship.

## The other home: Google Drive

This repo is the **source of truth** (data, sources, builders, verifiers,
documentation). The **published shelf** is the Google Drive folder
**Taryag/Rambam**: the four lists in printable/shareable form, reports,
foundation documents, and the archive of the original unverified drafts.
Sync happens at milestones only — a new dataset version or regenerated
list is pushed to Drive as the published copy in the same step that
produces it. Lists are never edited in Drive; they are regenerated here.

## Open decisions

- **Calendar spacing (A/B, open with David).** Protecting both days of
  every two-day Yom Tov makes 6–7-day blocks reviewing 12–14 mitzvos
  mathematically impossible; the built calendar optimizes spacing under
  full protection (typical review range 14–16). Alternative: protect
  only the first day of each Yom Tov, restoring 12–14. David to rule;
  the calendar locks after that.
- **Counters expansion:** Ramban's hasagos and the Bahag's count, toward
  the Matrix view (rows = mitzvah topics, columns = counters).
