# Cross-check sources — Kinyan Taryag Step 1

All sources fetched **2026-11-30**. Raw pages are frozen unchanged in `sources/`, except where a
note below says otherwise. A failed fetch is recorded plainly and was never treated as evidence.

## Frozen in `sources/`

| File | Source | URL | Fetch method / notes |
|---|---|---|---|
| `mamre-hakdamah-kelalit.html` | Mechon Mamre, Hakdamah to Mishneh Torah — general introduction | https://www.mechon-mamre.org/i/0000.htm | curl, raw HTML (25,608 bytes) |
| `mamre-hakdamah-mitzvot-aseh.html` | Mechon Mamre, Hakdamah — list of the 248 positive mitzvos, in Sefer HaMitzvot number order | https://www.mechon-mamre.org/i/0001.htm | curl, raw HTML (51,552 bytes) |
| `mamre-hakdamah-mitzvot-lo-saaseh.html` | Mechon Mamre, Hakdamah — list of the 365 negative mitzvos, in Sefer HaMitzvot number order | https://www.mechon-mamre.org/i/0002.htm | curl, raw HTML (84,615 bytes) |
| `mamre-hakdamah-chalukat-hasefarim.html` | Mechon Mamre, Hakdamah — חלוקת הספרים: per-hilchos enumeration (פרטן) of every mitzvah and the Rambam's stated per-sefer totals | https://www.mechon-mamre.org/i/0003.htm | curl, raw HTML (60,095 bytes). The placement witness: parsed into 83 hilchos / 613 פרטן phrases; counts tie exactly to 248 + 365 |
| `ou-taryag-intro.html` | OU Torah, Taryag project introduction — "Where do we find out about the 613 mitzvos?" | https://outorah.org/p/6603/ | curl, raw HTML (211,389 bytes). States the project's sources: Sefer HaMitzvos, Sefer HaChinuch (follows the Rambam's list, organized by parsha; editions differ in within-parsha ordering), Sefer HaMitzvos HaKatzar, SMaG, SMaK, Ramban's commentary |
| `ou-taryag-487.html` | OU Torah, Taryag article on Chinuch 487 (korban Pesach on a private altar) | https://outorah.org/p/6253 | curl, raw HTML (215,884 bytes) |
| `jewishbooks-chinuch-key.html` | Wiki Jewish Books — מפתח המצוות לפי ספר החינוך: Chinuch number + title for all 613 simanim | https://wiki.jewishbooks.org.il | curl, raw HTML (76,465 bytes). No Rambam numbers; used as a title witness. Its intro quotes the Chinuch: the count follows "החשבון שחשב אותן הרב הגדול רבינו משה בן מיימון" (the Rambam's count), ordered as written in the Torah |
| `hamichlol-chinuch-rambam-concordance.txt` | HaMichlol — מניין המצוות על פי ספר החינוך: full concordance, Chinuch number (Frankfurt-edition numbering — the page states: "המניין המובא כאן הוא מנין דפוס פרנקפורט, הנפוץ יותר") + name + corresponding Rambam number | https://www.hamichlol.org.il/מניין_המצוות_על_פי_ספר_החינוך | Raw HTML is Cloudflare-blocked; frozen as a transcription of the rendered page text (see gaps/errata below) |
| `hamichlol-supplement-rows.txt` | Same HaMichlol page — the rows missing from the transcription above | same URL | Copied verbatim from the live page rendering via the reading service, 2026-11-30 (page crawl dated 2026-11-07) |
| `chabad-613-list-extract.txt` | Chabad.org — "What are the 613 Mitzvot? The Full List of the Mitzvot", all 613 in Mishneh Torah (Yad) order | https://www.chabad.org/library/article_cdo/aid/756432/jewish/The-613-Commandments-Mitzvot.htm | Raw HTML is Cloudflare-blocked (challenge page only). Full list read via the reading service, 2026-11-30; the extract file holds only the items quoted in CROSSCHECK.md, verbatim |

## Gaps and errata in the frozen HaMichlol transcription (recorded, not silently fixed)

- The transcription in `hamichlol-chinuch-rambam-concordance.txt` is missing Chinuch rows
  95–104, 380–415, and 612–613 (those sections of the page render as tables and were dropped).
  They were recovered verbatim into `hamichlol-supplement-rows.txt`. With the supplement, the
  concordance parses to all 613 rows, Chinuch 1–613 each exactly once.
- One transcription error in the frozen text: the row for Chinuch 355 (דין ערכי שדות) reads
  "עשה קטז" (116); the live page reads "עשה קיז" (117), verified 2026-11-30. The report uses
  the live reading and flags the discrepancy wherever it matters (it affects no verdict:
  dataset aseh-116 ↔ Chinuch 354 and aseh-117 ↔ Chinuch 355 are both topic-consistent).

## Fetch failures (plain record; not evidence either way)

- Chabad.org via curl: Cloudflare "Just a moment..." challenge only. Worked around via the
  reading service (above).
- HaMichlol via curl (www and non-www, api.php, REST endpoints): Cloudflare-blocked. Read via
  the reading service.
- Hebrew Wikisource via curl: Wikimedia error page / HTTP 429. Via the reading service it
  works; its Sefer HaChinuch index confirms the two numbering editions (Frankfurt — "נפוץ יותר",
  more common — and the original Venice). Not otherwise used.
