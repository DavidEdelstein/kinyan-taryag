# Kinyan Taryag — the four standalone lists

**Verification: PASS** (`verify_lists.py`, run 2026-12-03) — list 1 covers simanim 1–613 exactly once with all 612 Rambam cross-refs matching the verified dataset and every siman under its correct parsha; list 2 places all 613 records with per-sefer totals matching the Hakdamah sequence [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74]; list 3 covers Aseh 1–248 and Lo Saaseh 1–365 exactly once, descriptions matching the dataset; all 14 Shorashim titles and 14 Hebrew quote snippets in the guide occur literally in the frozen Shorashim source.

All four documents are generated from the verified dataset `step1/data/mitzvot-canonical-v3.json` (Kinyan Taryag Step 1) — nothing hand-entered. Regenerate with `build_lists.py` + `build_shorashim.py`, then re-run `verify_lists.py`.

| File | What it is |
|---|---|
| `list-chinuch-by-parsha.md` | The mitzvos in the Chinuch's own order, grouped by parsha — Chinuch # · title (EN + HE) · pasuk · Rambam #. Chinuch 487 appears in its parsha (Re'eh) marked as having no Rambam counterpart; a closing note names Lo Saaseh 148 as the one Rambam mitzvah with no Chinuch entry. |
| `list-yad-hachazaka.md` | All 613 categorized by the Yad: Sefer (14) → Hilchos → mitzvos, each with Rambam # and Chinuch #. Per-sefer totals in the footer. (77 hilchos groups carry Torah-counted mitzvos; the Yad's other groups, e.g. Eruvin and Megillah v'Chanukah, contain none.) |
| `list-sefer-hamitzvos.md` | The Rambam's Sefer HaMitzvos as two plain groupings: Positive 1–248, then Negative 1–365; # · the Rambam's concise statement (EN + HE) · pasuk. Ten entries (Aseh 99–108) have no pasuk citation in the source and are marked —. |
| `shorashim-guide.md` | The 14 Shorashim: the Rambam's verbatim Hebrew title, a plain-English explanation, and the example the Rambam himself uses in each shoresh, with a verbatim Hebrew quote. Closes with a note on what the Shorashim are for. |

**Parsha source:** parsha assignment for list 1 comes from HaMichlol's "מניין המצוות על פי ספר החינוך" (Frankfurt Chinuch numbering), frozen 2026-11-30 and kept in `sources/` with full details in `sources/SOURCES.md`. No siman's parsha assignment was uncertain: the listing assigns all 613, each exactly once.
