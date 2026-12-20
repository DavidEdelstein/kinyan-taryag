# Hirsch / Horeb — frozen sources

All fetched 2026-12-04. Book-name convention in notes: Bereishis, Shemos, Vayikra, Bamidbar, Devarim.

## Primary sources

1. **horeb-german-1837-archiveorg_djvu.txt** — Full OCR text (DjVu) of the German original:
   *Horev: Versuche über Jissroels Pflichten in der Zerstreuung, zunächst für Jissroels denkende
   Jünglinge und Jungfrauen*, Samson Raphael Hirsch, Altona: Johann Friedrich Hammerich, 1837.
   - archive.org identifier: `horevversuchebe01hirsgoog` (Google Books scan, public domain).
   - URL: https://archive.org/download/horevversuchebe01hirsgoog/horevversuchebe01hirsgoog_djvu.txt
   - This is the edition used for: the preface (Vorerinnerung) quotes, the six part-titles and
     their subtitle-definitions, and the printed table of contents (Inhalt, pp. 716–719 of the book)
     + alphabetical Register at the end of the volume.
   - Caveat: Fraktur OCR is noisy (long-s, umlaut and Hebrew-word garbling). Every chapter title
     used in the map was cross-checked against the book's own running heads and/or the Hebrew
     translation headings below.

2. **horeb-german-1837-toc-and-register-extract.txt** — Convenience extract of the same file:
   the printed Inhalt (TOC) and the start of the Register.

3. **horeb-hebrew-sefaria-full.json** — The complete Hebrew translation of Horeb as hosted by
   Sefaria (the Ahrenzohn translation text; Sefaria ref "Horeb"), all 719 numbered units (§1–§719),
   fetched unit-by-unit from https://www.sefaria.org/api/texts/Horeb.<n> (n = 1..719), 0 errors.
   - Used for: the Hebrew chapter headings (each part restarts its chapter numbering א, ב, ג…),
     which fix the chapter sequence and the starting § of every chapter.
   - Sefaria index metadata frozen in **horeb-sefaria-shape.json**
     (https://www.sefaria.org/api/shape/Horeb): 719 units, 2,142 paragraphs.
   - Note: Sefaria carries NO English text for Horeb (Hebrew only), and its "Introduction" node
     is empty.

4. **nineteen-letters-{9,10,11,12,13,14,15}-sefaria.json** — Hirsch, *The Nineteen Letters*
   (Neunzehn Briefe über Judenthum, 1836), English translation as hosted by Sefaria
   (https://www.sefaria.org/api/texts/Nineteen_Letters.<n>).
   - Letters 11–14 contain Hirsch's own compact exposition of the six classes
     (Toroth + Mishpatim + Chukkim in Letter 11; Mitzvoth in Letter 12; Edoth in Letter 13;
     Avodah in Letter 14). Quoted verbatim in the foundation document.

## Editions identified but NOT frozen (access limits)

- **English Horeb**: *Horeb: A Philosophy of Jewish Laws and Observances*, trans. Dayan Dr.
  Isidore Grunfeld, Soncino Press, London 1962 (2nd ed. 1968). archive.org copies
  (`horebphilosophyo0001sams`, `horebphilosophyo0002sams`) are borrow-restricted
  (in copyright); Google Books is snippet-view only. Grunfeld's introduction is therefore
  quoted only as cited in secondary literature (see below), never directly.
- **Hebrew Horeb print editions**: trans. Moshe Zalman Ahrenzohn, Vilna (Romm): vol. 1
  (Toroth + Edoth) 1893 = HebrewBooks 41650; vol. 2 (Mishpatim, Chukkim, Mitzvos, Avodah)
  1895 = HebrewBooks 32364. Title pages via Wikimedia Commons. A newer Hebrew translation
  by Yitzchak Friedmann was published by Feldheim (2006).

## Secondary sources consulted (not frozen; cited in the doc as secondary)

- YUTorah lecture page on Hirsch (yutorah.org/lectures/lecture.cfm/812700) — popular summary
  claiming Hirsch "divided all 613 Mitzvot into six categories" (assessed in the doc).
- "Samson Raphael Hirsch's Bible Project: A Liberal Appreciation" (academia.edu) — quotes
  Grunfeld's introduction on the classification (p. XXII per the Tradition review): Hirsch
  "the first of our legal philosophers to try to classify the Commandments of the Torah by
  exclusively using the terms in the Torah."
- Hebrew Wikipedia, "חורב (ספר)" — publication history, the Moriah/Horeb two-part plan
  (per Nineteen Letters, Letter 19).
- Sefaria's own index description of Horeb (enDesc/heDesc) — "divides Jewish law into six
  categories, based on the author's unique classification."
