# Step 1 Alternate-Numbering Notes — Added (dataset v4)

Date: 2026-12-11 · Approved by David (accuracy and transparency about how these were historically published, without juggling two datasets — the canonical numbering stays exactly as in v3).

Source of findings: `editions/EDITIONS-REPORT.md` (2026-12-11), evidence frozen in `editions/sources/`. Applied by `apply_alt_numbering_notes.py` (deterministic, rerunnable — a rerun reproduced v4 byte-identically). Input `data/mitzvot-canonical-v3.json` is preserved unchanged (md5 `e8fa855efd9fd7ca9aadf6f4b2de221d` verified before and after; `qa/verify_v3.py` still passes on it); output is `data/mitzvot-canonical-v4.json`. Verified by `qa/verify_v4.py`: **RESULT: PASS** — 1,881 evidence literal checks, 0 failures; counts 248 + 365 = 613; Chinuch coverage 612/613 (only lo-saaseh-148 without; only siman 487 unheld); all 14 sefer totals; per-hilchos counts exact for 83/83 hilchos; divergences evidence verified; 24 errata targeted checks carried from v3; diff gate vs v3 clean (only the four records below differ, only by the added `alt_numbering_note` field; meta differs only in `version`/`derived_from`).

## Why

Two pairs in the dataset are numbered differently somewhere a reader might cross-check. The editions research settled what current publications actually print: the dataset's numbering is the Sefer HaMitzvos body numbering, and every modern edition of Sefer HaMitzvos (Kapach, Frankel, Bell/Chabad, Sefaria) prints it that way — so it stays canonical. But the alternate assignments are real and, for one pair, still published in every Mishneh Torah. Recording them as a note on the four records keeps the dataset honest about the historical publication picture — the disputes over exactly what makes up the 613 are part of the subject matter — without maintaining a second numbering system. Each note carries the plain-English explanation, the canonical and alternate assignments, and provenance citing the editions report.

## aseh-17 / aseh-18 — the two Sefer Torah mitzvos

This is not an edition variant. The Rambam himself ordered the pair king-first in Sefer HaMitzvos (17 = the king writes a Sefer Torah for himself, Devarim 17:18; 18 = every man, Devarim 31:19) and every-man-first in the short count at the head of Mishneh Torah (17 = every man, 18 = king). Both orders are still published today: all modern Sefer HaMitzvos editions print 17 = king, as this dataset does; all Mishneh Torah Hakdamah lists print 17 = every man. A reader cross-checking "Aseh 17" against a Mishneh Torah will find the other mitzvah — the note prevents that false alarm.

These two records also straddle the lists internally: their Sefer HaMitzvos description fields follow the body order, while their `mishneh_torah_intro` fields — and the `pasuk_ref` derived from them — follow the Hakdamah order, so each record's intro fields state the paired mitzvah. The notes say so explicitly; the display layer must not present the two field sets as one numbering.

Note added to aseh-17 (mirrored on aseh-18):

> Alternate numbering: in the Rambam's own short count at the head of Mishneh Torah (the Hakdamah list), this pair is reversed — Aseh 17 is every man writing a Sefer Torah for himself (Devarim 31:19) and Aseh 18 is the king (Devarim 17:18), so this mitzvah (the king) is #18 there. This is not an edition variant: the Rambam ordered the pair king-first in Sefer HaMitzvos and every-man-first in the Mishneh Torah short count, and both orders are still published today. All modern Sefer HaMitzvos editions (Kapach, Frankel, Bell/Chabad, Sefaria) print 17 = king, as this dataset does; all Mishneh Torah Hakdamah lists print 17 = every man. Note that this record straddles the two lists: its Sefer HaMitzvos description fields follow the body order (17 = king), while its mishneh_torah_intro fields — and the pasuk_ref derived from them — follow the Hakdamah order, so they state the every-man mitzvah.

## lo-saaseh-148 / lo-saaseh-149 — zar and bikkurim

Here one numbering has won in the books. Every Sefer HaMitzvos edition and every Mishneh Torah Hakdamah list checked agrees with this dataset: 148 = zar (non-kohen) eating kodshei kodashim (Shemos 29:33); 149 = kohen eating bikkurim before placement (Devarim 12:17). The reversed numerals (148 = bikkurim, 149 = zar) survive only in the reference layer — the OU Taryag and HaMichlol concordances and some editions of the Chabad daily-study schedule; Chabad.org carries a standing warning about the swap. The note is correspondingly smaller in implication: only concordance and schedule users will ever meet the alternate.

Note added to lo-saaseh-148 (mirrored on lo-saaseh-149):

> Alternate numbering: the OU Taryag and HaMichlol concordances reverse this pair (Lo Saaseh 148 = kohen eating bikkurim before placement, Devarim 12:17; 149 = zar eating kodshei kodashim, Shemos 29:33), so this mitzvah (zar) is #149 there; the reversal also appears in some editions of the Chabad daily-study schedule, and Chabad.org carries a standing warning about the swap. Every Sefer HaMitzvos edition and every Mishneh Torah Hakdamah list checked agrees with the numbering used here (148 = zar, 149 = bikkurim); the reversed numerals survive only in that reference layer, not in modern printed editions of Sefer HaMitzvos itself.

## Confirmation

- Canonical numbering unchanged: no record's number, description, placement, Chinuch pairing, or evidence was touched — the diff gate in `qa/verify_v4.py` proves v4 differs from v3 only by the four added `alt_numbering_note` objects and meta `version`/`derived_from`.
- `data/mitzvot-canonical-v3.json` untouched (md5 identical before/after).
- Note wording is drawn strictly from `editions/EDITIONS-REPORT.md`; no claims beyond it were added.
- The lists and the mesechtos mapping were not modified, and no Google Drive writes were made in this pass.
