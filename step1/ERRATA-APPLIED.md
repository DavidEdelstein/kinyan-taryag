# Step 1 Errata — Applied (dataset v3)

Date: 2026-11-30 · Approved by David ("do whatever is the accurate and correct way").

Source of findings: `step2/STEP2-REPORT.md` §6. Applied by `apply_errata.py` (deterministic, rerunnable — a rerun reproduced v3 byte-identically). Input `data/mitzvot-canonical-v2.json` is preserved unchanged (md5 verified before and after); output is `data/mitzvot-canonical-v3.json`. Verified by `qa/verify_v3.py`: **RESULT: PASS** — 1,881 evidence literal checks, 0 failures; counts 248 + 365 = 613; Chinuch coverage 612/613 (only lo-saaseh-148 without; only siman 487 unheld); all 14 sefer totals; per-hilchos counts exact for 83/83 hilchos; divergences evidence verified; 24 errata targeted checks; diff gate vs v2 clean (only the 6 records below differ, only in the fields shown).

## Root cause (verified against the frozen sources)

The dataset builder paired each record with the Mishneh Torah list entry at the same list position. In three places the Hakdamah / Mishneh Torah list orders entries differently from Sefer HaMitzvos, so intro/pasuk fields landed on the neighbouring record: the Mishneh Torah negative list runs Yom Kippur → Sukkot day 1 → Shemini Atzeret (segments 326/327/328) where Sefer HaMitzvos runs 327 Sukkot day 1, 328 Shemini Atzeret, 329 Yom Kippur; and it runs ransom-from-a-murderer (Num 35:31, segment 294) before ransom-for-exile (Num 35:32, segment 295) where Sefer HaMitzvos runs 295 exile, 296 murderer. Every corrected value below is the topically matching frozen segment, cleaned exactly as the original build cleaned it; the Sefer HaMitzvos descriptions and Chinuch pairings of all six records were already correct and were not touched.

One wording refinement on §6.2: it said lo-saaseh-295 "carries Bamidbar 35:31 in its description but 35:32 in pasuk_ref". Against the frozen sources, the record's Sefer HaMitzvos description was correct (35:32, exile); the swapped fields were the Mishneh Torah intro fields — from which pasuk_ref is derived — and the mirroring evidence quote. The correction below covers all of them.

## lo-saaseh-327 — not to work on the first day of Sukkot (Lev 23:35)

Justifying frozen source — `mishneh-torah-negative.json` segment 327 (Wikisource Mishneh Torah, Hebrew):

> שלא לעשות מלאכה בראשון של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לה; ויקרא כג,לו; במדבר כט,יב).

- **mishneh_torah_intro_he**
  - before: שלא לעשות מלאכה ביום הכיפורים, שנאמר בו "כל מלאכה, לא תעשו" (ויקרא טז,כט; ויקרא כג,כח; ויקרא כג,לא; במדבר כט,ז).
  - after: שלא לעשות מלאכה בראשון של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לה; ויקרא כג,לו; במדבר כט,יב).
- **mishneh_torah_intro_en**
  - before: Not to work on Yom Kippur, as [Leviticus 23:28] states concerning it: "Do not do any servile12The verse is quoted in the above manner in the published texts of the Mishneh Torah. There is, however, a printing error, for on Yom Kippur the Torah forbids all work, even those labors involved in the preparation of food. work."
  - after: Not to work on the first day of the festival [of Sukkot], as [Leviticus 23:35] states concerning it: "Do not do any servile work."
- **pasuk_ref_en**
  - before: Leviticus 23:28
  - after: Leviticus 23:35
- **evidence.mishneh_torah_intro_he**
  - before: שלא לעשות מלאכה ביום הכיפורים, שנאמר בו "כל מלאכה, לא תעשו" (ויקרא טז,כט; ויקרא כג,כח; ויקרא כג,לא; במדבר כט,ז).
  - after: שלא לעשות מלאכה בראשון של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לה; ויקרא כג,לו; במדבר כט,יב).

## lo-saaseh-328 — not to work on Shemini Atzeret (Lev 23:36)

Justifying frozen source — `mishneh-torah-negative.json` segment 328 (Wikisource Mishneh Torah, Hebrew):

> שלא לעשות מלאכה ביום שמיני של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לו; במדבר כט,לה).

- **mishneh_torah_intro_he**
  - before: שלא לעשות מלאכה בראשון של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לה; ויקרא כג,לו; במדבר כט,יב).
  - after: שלא לעשות מלאכה ביום שמיני של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לו; במדבר כט,לה).
- **mishneh_torah_intro_en**
  - before: Not to work on the first day of the festival [of Sukkot], as [Leviticus 23:35] states concerning it: "Do not do any servile work."
  - after: Not to work on the eighth day of the festival [of Sukkot], as [Leviticus 23:36] states concerning it: "Do not do any servile work."
- **pasuk_ref_en**
  - before: Leviticus 23:35
  - after: Leviticus 23:36
- **evidence.mishneh_torah_intro_he**
  - before: שלא לעשות מלאכה בראשון של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לה; ויקרא כג,לו; במדבר כט,יב).
  - after: שלא לעשות מלאכה ביום שמיני של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לו; במדבר כט,לה).

## lo-saaseh-329 — not to work on Yom Kippur (Lev 23:28)

Justifying frozen source — `mishneh-torah-negative.json` segment 326 (Wikisource Mishneh Torah, Hebrew):

> שלא לעשות מלאכה ביום הכיפורים, שנאמר בו "כל מלאכה, לא תעשו" (ויקרא טז,כט; ויקרא כג,כח; ויקרא כג,לא; במדבר כט,ז).

- **mishneh_torah_intro_he**
  - before: שלא לעשות מלאכה ביום שמיני של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לו; במדבר כט,לה).
  - after: שלא לעשות מלאכה ביום הכיפורים, שנאמר בו "כל מלאכה, לא תעשו" (ויקרא טז,כט; ויקרא כג,כח; ויקרא כג,לא; במדבר כט,ז).
- **mishneh_torah_intro_en**
  - before: Not to work on the eighth day of the festival [of Sukkot], as [Leviticus 23:36] states concerning it: "Do not do any servile work."
  - after: Not to work on Yom Kippur, as [Leviticus 23:28] states concerning it: "Do not do any servile12The verse is quoted in the above manner in the published texts of the Mishneh Torah. There is, however, a printing error, for on Yom Kippur the Torah forbids all work, even those labors involved in the preparation of food. work."
- **pasuk_ref_en**
  - before: Leviticus 23:36
  - after: Leviticus 23:28
- **evidence.mishneh_torah_intro_he**
  - before: שלא לעשות מלאכה ביום שמיני של חג, שנאמר בו "כל מלאכת עבודה, לא תעשו" (ויקרא כג,לו; במדבר כט,לה).
  - after: שלא לעשות מלאכה ביום הכיפורים, שנאמר בו "כל מלאכה, לא תעשו" (ויקרא טז,כט; ויקרא כג,כח; ויקרא כג,לא; במדבר כט,ז).

## lo-saaseh-295 — not to take ransom for an unintentional killer to exempt him from exile (Num 35:32)

Justifying frozen source — `mishneh-torah-negative.json` segment 295 (Wikisource Mishneh Torah, Hebrew):

> שלא ליקח כופר בגלות רוצח בשגגה, שנאמר "וְלֹא תִקְחוּ כֹּפֶר לָנוּס אֶל עִיר מִקְלָטוֹ" (במדבר לה, לב).

- **mishneh_torah_intro_he**
  - before: שלא ליקח כופר מן הרוצח, שנאמר "ולא תקחו כופר לנפש רוצח" (במדבר לה, לא).
  - after: שלא ליקח כופר בגלות רוצח בשגגה, שנאמר "וְלֹא תִקְחוּ כֹּפֶר לָנוּס אֶל עִיר מִקְלָטוֹ" (במדבר לה, לב).
- **mishneh_torah_intro_en**
  - before: Not to take a ransom from a murderer, as [Numbers 35:31] states: "Do not take a ransom for the life of a murderer."
  - after: Not to take a ransom in return for exile for a person who kills accidentally, as [Numbers 35:32] states: "And do not take a ransom [for having] to flee to his refuge city."
- **pasuk_ref_en**
  - before: Numbers 35:31
  - after: Numbers 35:32
- **pasuk_ref_he**
  - before: במדבר לה לא
  - after: במדבר לה לב
- **evidence.mishneh_torah_intro_he**
  - before: שלא ליקח כופר מן הרוצח, שנאמר "ולא תקחו כופר לנפש רוצח" (במדבר לה, לא).
  - after: שלא ליקח כופר בגלות רוצח בשגגה, שנאמר "וְלֹא תִקְחוּ כֹּפֶר לָנוּס אֶל עִיר מִקְלָטוֹ" (במדבר לה, לב).

## lo-saaseh-296 — not to take ransom for an intentional murderer (Num 35:31)

Justifying frozen source — `mishneh-torah-negative.json` segment 294 (Wikisource Mishneh Torah, Hebrew):

> שלא ליקח כופר מן הרוצח, שנאמר "ולא תקחו כופר לנפש רוצח" (במדבר לה, לא).

- **mishneh_torah_intro_he**
  - before: שלא ליקח כופר בגלות רוצח בשגגה, שנאמר "וְלֹא תִקְחוּ כֹּפֶר לָנוּס אֶל עִיר מִקְלָטוֹ" (במדבר לה, לב).
  - after: שלא ליקח כופר מן הרוצח, שנאמר "ולא תקחו כופר לנפש רוצח" (במדבר לה, לא).
- **mishneh_torah_intro_en**
  - before: Not to take a ransom in return for exile for a person who kills accidentally, as [Numbers 35:32] states: "And do not take a ransom [for having] to flee to his refuge city."
  - after: Not to take a ransom from a murderer, as [Numbers 35:31] states: "Do not take a ransom for the life of a murderer."
- **pasuk_ref_en**
  - before: Numbers 35:32
  - after: Numbers 35:31
- **pasuk_ref_he**
  - before: במדבר לה לב
  - after: במדבר לה לא
- **evidence.mishneh_torah_intro_he**
  - before: שלא ליקח כופר בגלות רוצח בשגגה, שנאמר "וְלֹא תִקְחוּ כֹּפֶר לָנוּס אֶל עִיר מִקְלָטוֹ" (במדבר לה, לב).
  - after: שלא ליקח כופר מן הרוצח, שנאמר "ולא תקחו כופר לנפש רוצח" (במדבר לה, לא).

## aseh-245 — business transactions (ona'ah / mekach u-memkar)

Only `pasuk_ref_en` was wrong, and uniquely here the frozen source itself is the problem: the Mishneh Torah English translation (Touger) prints "[Leviticus 22:14]" in this entry while its own Hebrew reads (ויקרא כה,יד) and Sefer HaMitzvos cites the verse explicitly:

> That is that He commanded us about the law of buying and selling - meaning the ways in which the sale between the seller and buyer is effectuated. And they already brought as a proof about these ways, His saying, "When you surely sell to your kinsman, or buy from the hand, etc." (Leviticus 25:14). A…

- **pasuk_ref_en**
  - before: Leviticus 22:14
  - after: Leviticus 25:14

The verbatim `mishneh_torah_intro_en` quote keeps the source's "[Leviticus 22:14]" typo, as a quote must; verify_v3.py asserts it still matches the frozen segment exactly. `pasuk_ref_he` already read ויקרא כה יד and is unchanged.

## Confirmation

- All three §6 claims were sustained against the frozen sources; no record was left unchanged on §6 grounds.
- `data/mitzvot-canonical-v2.json` untouched (md5 identical before/after; `qa/verify_v2.py` still passes on it).
- Each corrected record carries a flag with `errata: step2-findings-2026-11-30` describing the change.
- No Google Drive writes were made in this pass.
