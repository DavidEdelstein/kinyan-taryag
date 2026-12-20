# Frozen primary sources — Kinyan Taryag, Step 1

Fetched: **2026-11-30** from the Sefaria public API (no auth required).
Method: `GET https://www.sefaria.org/api/v3/texts/<ref>?version=english&version=primary`
Raw API responses saved **unchanged** in this folder. The v3 response carries both
versions used: Hebrew (primary) and English.

| File | Sefaria ref | Hebrew version | English version | Shape (sections) |
|---|---|---|---|---|
| `sefer-hamitzvot-positive.json` | Sefer HaMitzvot, Positive Commandments | Sefer HaMitzvot, Warsaw 1883 | Sefaria Edition 2021, trans. Rabbi Francis Nataf | 248 sections × 1 segment |
| `sefer-hamitzvot-negative.json` | Sefer HaMitzvot, Negative Commandments | Sefer HaMitzvot, Warsaw 1883 | Sefaria Edition 2021, trans. Rabbi Francis Nataf | 365 sections × 1 segment |
| `sefer-hamitzvot-shorashim.json` | Sefer HaMitzvot, Shorashim | Sefer HaMitzvot, Warsaw 1883 | Sefaria Edition 2021 | 14 sections (the 14 Shorashim) |
| `mishneh-torah-positive.json` | Mishneh Torah, Positive Mitzvot | Mishneh Torah (Rambam's Hakdamah list) | English translation as served by Sefaria | 248 segments |
| `mishneh-torah-negative.json` | Mishneh Torah, Negative Mitzvot | Mishneh Torah (Rambam's Hakdamah list) | English translation as served by Sefaria | 370 segments = 365 mitzvos + 5 closing Hakdamah paragraphs (segments 366–370, lettered א–ה in the Hebrew) |
| `sefer-hachinuch.json` | Sefer HaChinukh | Sefer HaChinukh (Torah-order, by siman) | English translation as served by Sefaria | 613 simanim × segments |
| `sefer-hamitzvot-links.json` | Sefaria link graph: `GET /api/links/Sefer HaMitzvot, {Positive,Negative} Commandments {n}` for all 613 entries | — | — | 613 raw link responses, keyed by ref |

**Correction discovered during the build (2026-11-30):** Sefaria's
"Mishneh Torah, Positive/Negative Mitzvot" lists are in **Sefer HaMitzvot
number order** (position N = mitzvah N — e.g. position 10 = Shema = Aseh 10,
position 19 = Birkas HaMazon = Aseh 19), *not* in Yad order. They therefore
cannot yield Yad placement by position. Placement is instead derived from
the **link graph**: most Sefer HaMitzvot entries link to the exact Mishneh
Torah hilchos location (e.g. Aseh 19 → "Mishneh Torah, Blessings 1"), and
111 entries link to their exact Sefer HaChinukh siman. Where the link graph
is silent, the build falls back to flagged text-similarity matching — see
REPORT.md for exact counts by method.

## Ref-discovery notes
- The Sefer HaMitzvot index nodes are named "Mitzvot Ase" / "Mitzvot Lo Taase";
  the API resolves them to the refs "Sefer HaMitzvot, Positive Commandments" /
  "Sefer HaMitzvot, Negative Commandments" used above.
- There is no book-level index titled "Mishneh Torah" and no ref
  "Mishneh Torah, Introduction" on Sefaria. Rambam's own list from the
  Hakdamah (Introduction) to the Mishneh Torah is served as the two refs
  "Mishneh Torah, Positive Mitzvot" and "Mishneh Torah, Negative Mitzvot".
  The list is ordered exactly as the mitzvos appear in the Yad (by sefer,
  then hilchos), which is what makes Yad placement derivable from it.
- Sefer HaChinuch's Sefaria title is spelled "Sefer HaChinukh"; its default
  node is addressed by siman (1–613, Torah order).

## What each source is used for
- **Sefer HaMitzvot lists** — the canonical Rambam numbering (Aseh 1–248,
  Lo Saaseh 1–365) and the description of each mitzvah.
- **Mishneh Torah Hakdamah list** — each mitzvah's concise statement and
  pasuk citation in Rambam's own list (number-ordered on Sefaria; see the
  correction note above).
- **Sefaria link graph** — Yad placement and gold-standard Chinuch matches:
  per-entry links to "Mishneh Torah, <Hilchos> <chapter>" and, for 111
  entries, to "Sefer HaChinukh <siman>". Fallbacks ( flagged in the data):
  text-similarity for Chinuch; capacity-constrained bullet similarity
  against the inherited structure draft for placement. The draft's
  per-hilchos counts serve only as capacity constraints / cross-check —
  never as a source of text.
- **Sefer HaChinuch** — Chinuch numbering (1–613), matched to Rambam records
  from the texts themselves; unmatched items are flagged, never forced.
- **Shorashim** — frozen for the project's Shorashim axis; not yet joined
  per-mitzvah in Step 1.
