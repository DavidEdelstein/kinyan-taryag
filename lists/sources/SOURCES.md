# Lists — parsha source

## HaMichlol, "מניין המצוות על פי ספר החינוך" (The count of the mitzvos according to Sefer HaChinuch)

- **URL:** https://www.hamichlol.org.il/מניין_המצוות_על_פי_ספר_החינוך
- **What it is:** a complete listing of the 613 mitzvos in the Chinuch's own order, organized by Sefer and Parsha, with each siman's name and its Rambam number. The numbering follows the Frankfurt edition of Sefer HaChinuch (the more common numbering), as the page itself states.
- **Fetched:** 2026-11-30 (frozen during Kinyan Taryag Step 1 cross-check; copied into this folder unchanged on 2026-12-03).
- **Files:** `hamichlol-chinuch-rambam-concordance.txt` (the page text as rendered) and `hamichlol-supplement-rows.txt` (rows 95–104, 380–415 and 612–613, which render as tables on the page and were dropped by the first transcription; recovered verbatim from the live page the same day).
- **Use here:** parsha assignment only, for `list-chinuch-by-parsha.md`. All titles, pesukim and Rambam pairings in the lists come from the verified dataset (step1/data/mitzvot-canonical-v3.json), not from this page.
- **Check:** parsing this listing assigns a parsha to all 613 simanim, each exactly once (see verify_lists.py).
