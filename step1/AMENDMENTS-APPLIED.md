# Kinyan Taryag — Step 1 Amendments Applied

**Date:** 2026-11-30 · **Approved by David:** 2026-11-30 (all 83 amendments,
as proposed in `crosscheck/CROSSCHECK.md`) · **Applied by:**
`apply_amendments.py` (deterministic, rerunnable — always rebuilds v2 from
the preserved original; a rerun on 2026-11-30 reproduced byte-identical
output).

## What was applied — 83 amendments, 0 conflicts

Every amendment's precondition (the record's current value vs the "now"
value documented in CROSSCHECK.md) was asserted before applying. All 83
preconditions matched; no item was ambiguous or contradictory, and none
had to be skipped.

| Category | Count | Source |
|---|---|---|
| A. Chinuch additions (matcher misses) | 51 | CROSSCHECK.md §1 — HaMichlol concordance |
| B. Chinuch corrections (19 reassignments + 1 removal) | 20 | CROSSCHECK.md §2 — HaMichlol concordance |
| C. Yad placement moves | 12 | CROSSCHECK.md §5 — Mechon Mamre Hakdamah |
| **Total** | **83** | |

Details:

- **A (51):** each previously unmatched record received its Chinuch siman,
  with titles taken from the frozen Sefer HaChinukh source (same title
  extraction as the original build) and method `crosscheck-concordance`.
  The stale "no Chinuch match" flag was removed from each record.
- **B (20):** 19 records had their Chinuch siman (and titles) corrected —
  mostly adjacent-pair swaps; `lo-saaseh-148`'s false Chinuch 215 was
  **removed** (genuine counting difference, below).
- **C (12):** aseh-248, lo-saaseh-303, lo-saaseh-157, aseh-23, aseh-181,
  aseh-195, aseh-114, aseh-27, aseh-90, aseh-94, lo-saaseh-262,
  lo-saaseh-346 moved to their Hakdamah placements (method
  `crosscheck-hakdamah`); superseded placement-derivation flags removed.
- Every amended record carries a flag with `amendment:
  crosscheck-2026-11-30`, the witness, and a description of the change —
  83 amendment flags in total (verified).

## The one genuine counting difference → `data/divergences.json`

Structured per David's List/Matrix decision (orphan lines / empty cells):

- **Chinuch 487** — the prohibition on offering the korban Pesach on a
  private altar (Deuteronomy 16:5): counted by the Chinuch, no Rambam
  counterpart. Entry carries the Chinuch's titles, full opening text
  (Hebrew + English) and a verbatim Hebrew evidence quote from the frozen
  Sefer HaChinukh source.
- **Rambam lo-saaseh-148** — a non-kohen eating kodeshei kodshim
  (Exodus 29:33): counted by the Rambam, omitted by the Chinuch. Entry
  carries the record's descriptions and a verbatim Hebrew evidence quote
  from the frozen Sefer HaMitzvot (negative) source, plus the 148/149
  edition-numbering note (OU/HaMichlol call it #149).

## Verification — `qa/verify_v2.py`: RESULT: PASS

- **Evidence:** 1,881 literal checks, **0 failures** — all v1 evidence
  checks still pass on v2 (Sefer HaMitzvot + Mishneh Torah list quotes
  literal in the frozen sources; all Sefaria link refs in the frozen
  link graph).
- **Counts:** 248 aseh + 365 lo-saaseh = 613 records; numbers complete
  and unique; ids unique.
- **Chinuch coverage:** exactly **612/613** records carry a Chinuch
  siman; simanim 1–613 are each held exactly once **except 487, held by
  none**; **lo-saaseh-148 is the only record without a Chinuch siman**.
- **Yad totals:** all 14 per-sefer totals match the Hakdamah exactly —
  [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74] — and
  per-hilchos counts (including the aseh/lo-saaseh split) match the
  Hakdamah enumeration for **83/83 hilchos**.
- **Divergences:** both evidence quotes occur literally in their frozen
  sources.
- The original verifier (`qa/verify_dataset.py`) still passes on the
  original file (with its documented totals warnings — those describe
  v1, and are the deviations v2 resolves).

## File inventory

| File | Status |
|---|---|
| `data/mitzvot-canonical.json` | **Original, preserved unchanged** (md5 `3875910e608d86181c5b2643465fb623` before and after this pass) |
| `data/mitzvot-canonical-v2.json` | **New** — original + the 83 amendments; meta updated (`version`, `derived_from`, `chinuch_matched: 612`, corrected per-sefer totals) |
| `data/divergences.json` | **New** — the Chinuch 487 ↔ lo-saaseh-148 divergence pair |
| `apply_amendments.py` | **New** — the deterministic amendment script |
| `qa/verify_v2.py` | **New** — v2 verifier (v1's `qa/verify_dataset.py` untouched) |
| `REPORT.md` | Appended "Erratum (2026-11-30)" note correcting the lo-saaseh-157 sefer-accounting sentence (CROSSCHECK.md §8 item 4); original text preserved |
| `crosscheck/CROSSCHECK.md` | Unchanged — the amendment source of record |

No Google Drive writes were made.
