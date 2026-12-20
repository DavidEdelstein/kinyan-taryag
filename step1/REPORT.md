# Kinyan Taryag — Step 1 Report: verified canonical dataset

Built 2026-11-30. Everything below is reproducible:
`python3 build_dataset.py && python3 qa/verify_dataset.py`

## What was frozen (step1/sources/, see SOURCES.md for refs/URLs)

Raw Sefaria v3 API responses, saved unchanged, fetched 2026-11-30:

| Source | Contents |
|---|---|
| Sefer HaMitzvot, Positive Commandments | 248 entries (Warsaw 1883 Hebrew; Sefaria Edition 2021 English) |
| Sefer HaMitzvot, Negative Commandments | 365 entries |
| Sefer HaMitzvot, Shorashim | the 14 principles (frozen; not yet joined per-mitzvah) |
| Mishneh Torah, Positive / Negative Mitzvot | Rambam's own list: 248 + 365 entries (negative file has 370 segments — the last 5 are the Hakdamah's closing paragraphs, excluded from the data) |
| Sefer HaChinukh | all 613 simanim, Hebrew + English |
| Sefaria link graph | `/api/links/` responses for all 613 Sefer HaMitzvot entries |

## The dataset (step1/data/mitzvot-canonical.json)

613 records, one per mitzvah, keyed `aseh-1…248` / `lo-saaseh-1…365`, each with:
description (Hebrew + English, from Sefer HaMitzvot), the concise statement
from Rambam's Mishneh Torah list (Hebrew + English), pasuk citation
(English for 603/613 records, Hebrew for 552/613 — extracted from the
sources' own citations; absent where the source entry gives none in the
parsed form), Yad placement (sefer + hilchos + derivation method), Chinuch
number + title where matched, an **evidence** object, and per-record flags.

## Verification (qa/verify_dataset.py) — RESULT: PASS, with totals warnings

- **Evidence: 1,881 literal checks, 0 failures.** Every record's Sefer
  HaMitzvot Hebrew quote and Mishneh Torah list Hebrew quote occurs
  literally in its frozen source; every Sefaria link ref used as evidence
  occurs in the frozen link graph.
- **Counts tie exactly:** 248 aseh + 365 lo-saaseh = 613; numbers complete
  and unique; ids unique.
- **Yad placement coverage: 613/613.**
- **Chinuch consistency:** matched numbers unique; every unmatched record
  carries a flag; every link-matched record carries its link evidence.

## Coverage by derivation method

**Chinuch — 562/613 matched (91.7%):**
- 111 by the Sefaria link graph (gold standard — the entry itself links
  to its Chinukh siman)
- 451 by text similarity (Hebrew + English Dice over titles/definitions,
  polarity-constrained, threshold + ambiguity-margin rules)
- 51 unmatched → flagged, each with its best rejected candidate as a
  review hint (Appendix A); the same 51 simanim are listed from the
  Chinuch side in Appendix B.

Cross-check: on the 281 Chinuch↔Rambam pairs extractable from the
inherited (unverified) mesechtos mapping draft, the dataset agrees with
the draft in the large majority of cases; in the disagreements that were
hand-adjudicated against the frozen sources, the dataset was right and
the draft wrong (e.g. draft gives Aseh 206 = Chinuch 406; the source text
of Aseh 206 is "love your neighbor" = Chinuch 243, which the dataset has;
draft gives Aseh 80 = Chinuch 598; source text is pidyon bechor = Chinuch
392, which the dataset has).

**Yad placement — 613/613 placed:**
- 529 by a single Sefaria link to "Mishneh Torah, <Hilchos> <chapter>"
- 15 where an entry links to two hilchos — chosen by capacity/similarity,
  all flagged (Appendix D)
- 69 with no link — capacity-constrained similarity against the inherited
  structure draft's per-hilchos description bullets, all flagged with
  scores (Appendix D). Spot-checked fallbacks land correctly in most
  cases (Yibum→Yibum va'Chalitzah, Challah→Bikkurim, flying insects→
  Ma'akhalos Assuros), but at least one is probably wrong: **aseh-248
  (inheritance) was placed in Hilchos Nedarim; its true home is Hilchos
  Nachalos** — left as placed, flagged, for review rather than silently
  hand-corrected.

## Per-sefer totals — 8/14 exact (the honest blemish)

Assigned totals: [74, 11, 35, 17, 69, 26, 67, 104, 39, 20, 37, 18, 22, 74]
vs expected [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74].
Sum is 613 either way. The six deviations were traced to named records:

- **Sefer 1 (Madda) −1 and Sefer 11 (Nezikin) +1:** lo-saaseh-303
  ("not to embarrass") — its only Sefaria MT link points to Hilchos
  Chovel u'Mazik (where the *damages* for embarrassment are codified);
  its counting home is Hilchos De'os. A secondary-location link.
- **Sefer 5 (Kedushah) −1 and Sefer 6 (Hafla'ah) +1 (part):**
  lo-saaseh-157 ("not to violate a vow") links to Hilchos Shevuos
  (Oaths 6), while the draft counts it in Nedarim.
- **Sefer 6 +1 (part) and Sefer 13 (Mishpatim) −1:** the aseh-248
  fallback error above (Nedarim instead of Nachalos).
- **Sefer 8 (Avodah) +1:** aseh-23 ("Levites serve in the Sanctuary")
  links to Hilchos Beis HaBechirah; the draft counts it in K'lei
  HaMikdash (same sefer, so this alone would net zero — the sefer's +1
  arises because K'lei HaMikdash's count was backfilled by fallback
  placements). A genuine source-vs-draft disagreement, flagged.

These are exactly the kind of items David's review pass exists for; none
was smoothed over.

## Known limitations

1. **The Mishneh Torah list on Sefaria is number-ordered, not Yad-ordered**
   (discovered during the build; documented in SOURCES.md). Placement
   therefore rests on the link graph + fallbacks, not on list position.
2. **Similarity matches are probabilistic.** The 451 similarity-based
   Chinuch matches and 69 fallback placements carry scores/flags and
   should be treated as review-queue items, not as verified facts. The
   111 link-based Chinuch matches and 529 link-based placements are
   source-stated.
3. **6 link-vs-similarity Chinuch disagreements** (Appendix C): in each,
   one method is wrong; the link was used. (Example: aseh-17/aseh-18 —
   the two Torah-scroll mitzvos — are swapped between the methods.)
4. **Per-hilchos counts come from the inherited draft** (used only as
   capacity constraints and as the totals benchmark). Where a Sefaria
   link and the draft disagree, the dataset follows the link and flags
   the conflict (3 capacity conflicts, Appendix E) — but if a draft
   count is wrong somewhere that no link contradicts, a totals deviation
   could be the draft's error rather than the dataset's.
5. **Shorashim are frozen but not joined** — no per-mitzvah shoresh
   attribution was attempted in Step 1; that is a separate, harder
   derivation (the Shorashim explain counting decisions, they do not
   index mitzvos).
6. **Pasuk citations are extracted, not curated:** 10 records lack an
   English citation and 61 lack a parsed Hebrew citation because the
   source entries cite differently (e.g. "ibid.", multiple pesukim, or
   citation embedded mid-sentence). The full source text is in every
   record, so nothing is lost — only the convenience field is empty.
7. The Sefer HaMitzvot entries used are Sefaria's one-segment-per-mitzvah
   listing text (the concise statement with its sources), not the full
   discursive Sefer HaMitzvot treatment of each mitzvah.

## Files

- `sources/` — 6 frozen API responses + `sefer-hamitzvot-links.json` + `SOURCES.md`
- `data/mitzvot-canonical.json` — the dataset (613 records, 195 flags)
- `build_dataset.py` — the build (deterministic, rerunnable)
- `qa/verify_dataset.py` — the verification harness (exit 0 = PASS)
- `REPORT.md` — this file; appendices list **every** flag

## Appendix A — Records with no Chinuch match (51)

Each carries its best rejected candidate as a review hint. These are
matcher misses and/or genuine Chinuch↔Rambam counting differences —
unresolved, by design.

- `aseh-120` — To leave pe'ah. — best candidate: Chinuch 216 (מִצְוַת פֵּאָה, score 0.253)
- `aseh-123` — To leave the incompletely formed grape clusters.
- `aseh-127` — To separate a tithe of grain [and give it] to the Levites, as [Leviticus 27:30] states: "A — best candidate: Chinuch 395 (מִצְוַת מַעֲשֵׂר רִאשׁוֹן, score 0.207)
- `aseh-135` — To refrain from agricultural work [in the seventh year], as [Exodus 34:21] states: "From p — best candidate: Chinuch 112 (מִצְוַת שְׁבִיתַת הָאָרֶץ בִּשְׁנַת הַשְּׁמִטָּה, score 0.24)
- `aseh-152` — To check the signs [with which] fish [are identified as kosher], as [Leviticus 11:9] state
- `aseh-154` — To rest on the Sabbath, as [Exodus 23:12] states: "Rest on the seventh day...." — best candidate: Chinuch 85 (מִצְוַת שְׁבִיתָה בְּשַׁבָּת, score 0.238)
- `aseh-159` — To rest on the first day of Pesach, as [Exodus 12:16] states: "And on the first day, it sh — best candidate: Chinuch 300 (מִצְוַת שְׁבִיתָה בִּשְׁבִיעִי שֶׁל פֶּסַח, score 0.229)
- `aseh-160` — To rest on the seventh day [of the festival], as [Exodus 12:16] states: "On the seventh da — best candidate: Chinuch 300 (מִצְוַת שְׁבִיתָה בִּשְׁבִיעִי שֶׁל פֶּסַח, score 0.252)
- `aseh-164` — To fast on the tenth [of this month, Yom Kippur,] as [Leviticus 16:29] states: "On the ten — best candidate: Chinuch 313 (מִצְוַת תַּעֲנִית בְּיוֹם עֲשִׂירִי בְּתִשְׁרֵי, score 0.365)
- `aseh-165` — To rest on [this] fast day, as [Leviticus 16:31] states: "It shall be a Sabbath of Sabbath — best candidate: Chinuch 313 (מִצְוַת תַּעֲנִית בְּיוֹם עֲשִׂירִי בְּתִשְׁרֵי, score 0.222)
- `aseh-167` — To rest on the eighth day of the festival of Sukkot, as [Leviticus 23:36] states: "On the  — best candidate: Chinuch 321 (מִצְוַת שְׁבִיתָה מִמְּלָאכָה בְּיוֹם שְׁמִינִי שֶׁל סֻכּוֹת, score 0.32)
- `aseh-168` — To dwell in a sukkah for seven days, as [Leviticus 23:42] states: "And you shall dwell in  — best candidate: Chinuch 325 (מִצְוַת יְשִׁיבַת סֻכָּה, score 0.382)
- `aseh-180` — To [punish] false witnesses [by] giving them the same penalty that they wish to have impos — best candidate: Chinuch 524 (לַעֲשׂוֹת לְעֵד זוֹמֵם כַּאֲשֶׁר זָמַם, score 0.212)
- `aseh-190` — To wage a voluntary war according to the laws prescribed by the Torah, as [Deuteronomy 20:
- `aseh-195` — To give charity, as [Deuteronomy 15:8] states: "You shall surely open your hand [to your p — best candidate: Chinuch 479 (מִצְוַת צְדָקָה, score 0.229)
- `aseh-212` — To be fruitful and multiply, as [Genesis 9:7] states: "Be fruitful and multiply."
- `aseh-215` — To circumcise a son, as [Leviticus 12:3] states: "On the eighth day, the flesh of his fore
- `aseh-222` — To divorce with a get, as [Deuteronomy 24:1] states: "And he shall write a bill of divorce — best candidate: Chinuch 579 (הָרוֹצֶה לְגָרֵשׁ אֶת אִשְׁתּוֹ שֶׁיְּגָרְשֶׁנָּה בְּגֵט, score 0.267)
- `aseh-227` — For a court to execute by strangulation, as [Leviticus 20:10] states: "The adulterer and t — best candidate: Chinuch 47 (מִצְוַת בֵּית דִּין לַהֲרֹג בְּחֶנֶק הַמְּחֻיָּב, score 0.292)
- `aseh-239` — To judge a thief, obligating him for payment or execution, as [Exodus 21:37] states: "Shou — best candidate: Chinuch 54 (מִצְוַת בֵּית דִּין לָדוּן גַּנָּב בְּתַשְׁלוּמִין אוֹ בְּמִיתָה, score 0.269)
- `aseh-245` — To render judgment [in questions] regarding business transactions, as [Leviticus 22:14] st
- `lo-saaseh-1` — The first mitzvah of the negative commandments is not to consider the thought that there i
- `lo-saaseh-2` — Not to make an idol - not to make one oneself or have one made for oneself by others - as  — best candidate: Chinuch 27 (שֶׁלֹּא לַעֲשׂוֹת פֶּסֶל, score 0.211)
- `lo-saaseh-35` — Not to cast spells, as [Deuteronomy 18:11] states: "[There shall not be found among you...
- `lo-saaseh-36` — Not to consult an ov, as [Deuteronomy, ibid.] states: "[There shall not be found among you
- `lo-saaseh-37` — Not to consult a yid'oni, as [Deuteronomy, ibid.] states: "[There shall not be found among
- `lo-saaseh-43` — Not to shave the temples of our heads, as do the worshipers of false gods, as [Leviticus 1 — best candidate: Chinuch 251 (שֶׁלֹּא לְהַקִּיף פְּאַת הָרֹאשׁ, score 0.238)
- `lo-saaseh-60` — The prohibition against blessing [i.e., cursing] God's name, as [Exodus 22:27] states: "Do
- `lo-saaseh-62` — Not to take an oath in vain, as [Exodus 20:7] states: "Do not take the name of God, your L — best candidate: Chinuch 30 (שֶׁלֹּא לִשָּׁבַע לַשָּׁוְא, score 0.283)
- `lo-saaseh-67` — Not to interrupt the watch held around the Temple, as [Leviticus 18:30] states: "And you s
- `lo-saaseh-85` — Not to duplicate the composition of the incense offering, as [Exodus 30:37] states: "Do no — best candidate: Chinuch 110 (שֶׁלֹּא לַעֲשׂוֹת בְּמַתְכֹּנֶת הַקְּטֹרֶת, score 0.232)
- `lo-saaseh-87` — For the [High Priest's] breastplate not to come loose from the ephod, as [Exodus 28:28] st
- `lo-saaseh-90` — Not to slaughter sacred offerings outside [the Temple], as [Leviticus 17:3-4] states: "A p — best candidate: Chinuch 186 (שֶׁלֹּא לִשְׁחֹט קָדָשִׁים חוּץ לָעֲזָרָה, score 0.233)
- `lo-saaseh-110` — Not to sell a field that has been dedicated, as [Leviticus 27:28] states: "It shall not be
- `lo-saaseh-120` — Not to allow the meat of the thanksgiving offering to remain until the morning, as [Leviti
- `lo-saaseh-131` — Not to eat sacrificial meat that has remained past the limits allotted for its consumption
- `lo-saaseh-135` — For an uncircumcised person not to partake of terumah or other consecrated foods. This con
- `lo-saaseh-136` — For a priest who is impure not to partake of terumah, as [Leviticus 22:4] states: "Any of  — best candidate: Chinuch 279 (שֶׁלֹּא יֹאכַל כֹּהֵן טָמֵא תְּרוּמָה, score 0.334)
- `lo-saaseh-184` — Not to consume blood, as [Leviticus 7:26] states: "Do not consume any blood."
- `lo-saaseh-194` — Not to drink wine used for idolatrous libations, as [Deuteronomy 32:38] states: "...who at
- `lo-saaseh-211` — Not to gather the [individual] stalks that fall in the harvest, as [Leviticus, ibid.] stat
- `lo-saaseh-247` — Not to wrong [a colleague by withholding his due], as [Leviticus 19:13] states: "Do not wr
- `lo-saaseh-270` — Not to leave an animal fallen under its load on the road, as [Deuteronomy 22:4] states: "Y — best candidate: Chinuch 540 (שֶׁלֹּא לְהַנִּיחַ בֶּהֱמַת חֲבֵרוֹ נוֹפֶלֶת תַּחַת מַשָּׂאָהּ, score 0.314)
- `lo-saaseh-312` — Not to reject the authority of the court, as [Deuteronomy 17:11] states: "Do not swerve fr — best candidate: Chinuch 496 (שֶׁלֹּא לָסוּר מִדִּבְרֵיהֶם, score 0.219)
- `lo-saaseh-316` — Not to curse a nasi - i.e., the king or the head of the academy in Eretz Yisrael - as [Exo
- `lo-saaseh-320` — Not to work on the Sabbath, as [Exodus 20:10] states: "Do not do any work." — best candidate: Chinuch 32 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בְּשַׁבָּת, score 0.295)
- `lo-saaseh-323` — Not to work on the first day of Pesach, as [Leviticus 23:7] states concerning it: "Do not  — best candidate: Chinuch 298 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בְּיוֹם רִאשׁוֹן שֶׁל פֶּסַח, score 0.373)
- `lo-saaseh-327` — Not to work on Yom Kippur, as [Leviticus 23:28] states concerning it: "Do not do any servi — best candidate: Chinuch 298 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בְּיוֹם רִאשׁוֹן שֶׁל פֶּסַח, score 0.232)
- `lo-saaseh-329` — Not to work on the eighth day of the festival [of Sukkot], as [Leviticus 23:36] states con — best candidate: Chinuch 298 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בְּיוֹם רִאשׁוֹן שֶׁל פֶּסַח, score 0.256)
- `lo-saaseh-336` — Not to have intimate relations with one's daughter. Why was this prohibition not explicitl
- `lo-saaseh-348` — Not to perform a sexual act with an animal, as [Leviticus 18:23] states: "And do not lie c

## Appendix B — Chinuch simanim matched to no Rambam record (51)

- Chinuch 1 (מִצְוַת פְּרִיָּה וּרְבִיָּה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 2 (מִצְוַת מִילָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 12 (שֶׁלֹּא לֶאֱכֹל מִכָּל דָּבָר שֶׁיֵּשׁ בּוֹ חָמֵץ) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 26 (שֶׁלֹּא נַאֲמִין בֶּאֱלֹהַּ בִּלְתִּי ה' לְבַדּוֹ) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 27 (שֶׁלֹּא לַעֲשׂוֹת פֶּסֶל) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 30 (שֶׁלֹּא לִשָּׁבַע לַשָּׁוְא) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 32 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בְּשַׁבָּת) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 35 (שֶׁלֹּא לְגַלּוֹת עֶרְוַת אֵשֶׁת אִישׁ) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 47 (מִצְוַת בֵּית דִּין לַהֲרֹג בְּחֶנֶק הַמְּחֻיָּב) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 54 (מִצְוַת בֵּית דִּין לָדוּן גַּנָּב בְּתַשְׁלוּמִין אוֹ בְּמִיתָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 69 (שֶׁלֹּא לְקַלֵּל הַדַּיָּן) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 70 (לָאו דְּבִרְכַּת הַשֵּׁם) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 85 (מִצְוַת שְׁבִיתָה בְּשַׁבָּת) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 100 (שֶׁלֹּא יִזַּח הַחֹשֶׁן מֵעַל הָאֵפוֹד) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 110 (שֶׁלֹּא לַעֲשׂוֹת בְּמַתְכֹּנֶת הַקְּטֹרֶת) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 111 (שֶׁלֹּא לֶאֱכֹל וְלִשְׁתּוֹת תִּקְרֹבֶת עֲבוֹדָה זָרָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 112 (מִצְוַת שְׁבִיתַת הָאָרֶץ בִּשְׁנַת הַשְּׁמִטָּה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 148 (שֶׁלֹּא נֹאכַל דַּם בְּהֵמָה חַיָּה וָעוֹף) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 153 (מִצְוַת בְּדִיקַת סִימָנֵי בְּהֵמָה וְחַיָּה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 167 (שֶׁלֹּא יֹאכַל טָמֵא מִן הַקֳּדָשִׁים) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 186 (שֶׁלֹּא לִשְׁחֹט קָדָשִׁים חוּץ לָעֲזָרָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 195 (שֶׁלֹּא לְגַלּוֹת עֶרְוַת הַבַּת) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 216 (מִצְוַת פֵּאָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 220 (מִצְוַת הַנָּחַת פְּאַת הַכֶּרֶם) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 228 (שֶׁלֹּא לַעֲשֹׁק) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 241 (שֶׁלֹּא לִנְקֹם) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 251 (שֶׁלֹּא לְהַקִּיף פְּאַת הָרֹאשׁ) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 279 (שֶׁלֹּא יֹאכַל כֹּהֵן טָמֵא תְּרוּמָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 298 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בְּיוֹם רִאשׁוֹן שֶׁל פֶּסַח) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 300 (מִצְוַת שְׁבִיתָה בִּשְׁבִיעִי שֶׁל פֶּסַח) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 305 (שֶׁלֹּא לֶאֱכֹל כַּרְמֶל מִתְּבוּאָה חֲדָשָׁה עַד הַיּוֹם הַהוּא) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 308 (מִצְוַת שְׁבִיתָה מִמְּלָאכָה בְּיוֹם עֲצֶרֶת) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 313 (מִצְוַת תַּעֲנִית בְּיוֹם עֲשִׂירִי בְּתִשְׁרֵי) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 315 (שֶׁלֹּא לַעֲשׂוֹת מְלָאכָה בַּעֲשָׂרָה בְּתִשְׁרֵי) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 317 (מִצְוַת שְׁבִיתָה מִמְּלָאכָה בְּיוֹם הַכִּפּוּרִים) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 321 (מִצְוַת שְׁבִיתָה מִמְּלָאכָה בְּיוֹם שְׁמִינִי שֶׁל סֻכּוֹת) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 325 (מִצְוַת יְשִׁיבַת סֻכָּה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 336 (מִצְוַת עֲשִׂיַּת דִּין בֵּין לוֹקֵחַ וּמוֹכֵר) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 358 (שֶׁלֹּא יִמָּכֵר קַרְקַע שֶׁהֶחְרִימוּ אוֹתָהּ בְּעָלִים אֶלָּא תִּנָּתֵן לַכֹּהֲנִים) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 391 (שֶׁלֹּא לְבַטֵּל שְׁמִירַת הַמִּקְדָּשׁ) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 395 (מִצְוַת מַעֲשֵׂר רִאשׁוֹן) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 479 (מִצְוַת צְדָקָה) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 487 (שֶׁלֹּא לְהַקְרִיב קָרְבַּן פֶּסַח בְּבָמַת יָחִיד) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 496 (שֶׁלֹּא לָסוּר מִדִּבְרֵיהֶם) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 512 (שֶׁלֹּא לַחֲבֹר חֶבֶר) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 513 (שֶׁלֹּא לִשְׁאֹל בְּבַעַל אוֹב) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 514 (שֶׁלֹּא לִשְׁאֹל בְּיִדְּעוֹנִי) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 524 (לַעֲשׂוֹת לְעֵד זוֹמֵם כַּאֲשֶׁר זָמַם) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 527 (לִשְׁלֹחַ שָׁלוֹם לְעָרִים שֶׁצָּרִים עֲלֵיהֶן) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 540 (שֶׁלֹּא לְהַנִּיחַ בֶּהֱמַת חֲבֵרוֹ נוֹפֶלֶת תַּחַת מַשָּׂאָהּ) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)
- Chinuch 579 (הָרוֹצֶה לְגָרֵשׁ אֶת אִשְׁתּוֹ שֶׁיְּגָרְשֶׁנָּה בְּגֵט) is not matched to any Rambam record (unmatched siman — may be a Chinuch-only counting difference or a matcher miss)

## Appendix C — Chinuch link-vs-similarity disagreements (6)

The Sefaria link was used in every case; the similarity match is recorded
here because one of the two is wrong and a reviewer should decide which.

- `aseh-17` — Sefaria link gives Chinuch 503, but text-similarity matched that siman to aseh-18; link used — review
- `aseh-18` — Sefaria link gives Chinuch 613, but text-similarity matched that siman to aseh-17; link used — review
- `aseh-50` — Sefaria link gives Chinuch 320, but text-similarity matched that siman to aseh-168; link used — review
- `aseh-51` — Sefaria link gives Chinuch 322, but text-similarity matched that siman to aseh-46; link used — review
- `aseh-104` — Sefaria link gives Chinuch 178, but text-similarity matched that siman to aseh-102; link used — review
- `aseh-107` — Sefaria link gives Chinuch 398, but text-similarity matched that siman to aseh-106; link used — review

## Appendix D — Yad placements by fallback (69) and multiple-link choice (15)

Fallback placements are the least certain data in the dataset; every one
is listed here with its similarity score.

- `lo-saaseh-215` → Sefer Zera'im / Hilchos Kilayim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Kilayim by bullet similarity (score 0.38) — review
- `aseh-11` → Sefer HaMadda / Hilchos Talmud Torah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Talmud Torah by bullet similarity (score 0.33) — review
- `aseh-133` → Sefer Zera'im / Hilchos Bikkurim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Bikkurim by bullet similarity (score 0.33) — review
- `aseh-18` → Sefer Ahavah / Hilchos Tefillin, Mezuzah, v'Sefer Torah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Tefillin, Mezuzah, v'Sefer Torah by bullet similarity (score 0.33) — review
- `lo-saaseh-356` → Sefer Nashim / Hilchos Geirushin — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Geirushin by bullet similarity (score 0.30) — review
- `lo-saaseh-70` → Sefer Avodah / Hilchos Bi'as HaMikdash — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Bi'as HaMikdash by bullet similarity (score 0.29) — review
- `aseh-113` → Sefer Taharah / Hilchos Parah Adumah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Parah Adumah by bullet similarity (score 0.29) — review
- `aseh-128` → Sefer Zera'im / Hilchos Ma'aser Sheni v'Neta Reva'i — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aser Sheni v'Neta Reva'i by bullet similarity (score 0.28) — review
- `aseh-168` → Sefer Zemanim / Hilchos Shofar v'Sukkah v'Lulav — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Shofar v'Sukkah v'Lulav by bullet similarity (score 0.28) — review
- `lo-saaseh-61` → Sefer Hafla'ah / Hilchos Shevuos — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Shevuos by bullet similarity (score 0.28) — review
- `lo-saaseh-151` → Sefer Zera'im / Hilchos Ma'aser Sheni v'Neta Reva'i — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aser Sheni v'Neta Reva'i by bullet similarity (score 0.27) — review
- `lo-saaseh-141` → Sefer Zera'im / Hilchos Ma'aser Sheni v'Neta Reva'i — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aser Sheni v'Neta Reva'i by bullet similarity (score 0.25) — review
- `aseh-169` → Sefer Zemanim / Hilchos Shofar v'Sukkah v'Lulav — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Shofar v'Sukkah v'Lulav by bullet similarity (score 0.26) — review
- `lo-saaseh-122` → Sefer Korbanos / Hilchos Korban Pesach — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Korban Pesach by bullet similarity (score 0.25) — review
- `aseh-33` → Sefer Avodah / Hilchos K'lei HaMikdash — no Mishneh Torah link in Sefaria link graph; placed in Hilchos K'lei HaMikdash by bullet similarity (score 0.25) — review
- `lo-saaseh-142` → Sefer Zera'im / Hilchos Ma'aser Sheni v'Neta Reva'i — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aser Sheni v'Neta Reva'i by bullet similarity (score 0.20) — review
- `lo-saaseh-250` → Sefer Kinyan / Hilchos Mechirah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Mechirah by bullet similarity (score 0.23) — review
- `aseh-99` → Sefer Taharah / Hilchos Metamei Mishkav u'Moshav — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Metamei Mishkav u'Moshav by bullet similarity (score 0.22) — review
- `lo-saaseh-152` → Sefer Zera'im / Hilchos Ma'aser Sheni v'Neta Reva'i — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aser Sheni v'Neta Reva'i by bullet similarity (score 0.22) — review
- `aseh-77` → Sefer Korbanos / Hilchos Mechusrei Kapparah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Mechusrei Kapparah by bullet similarity (score 0.15) — review
- `aseh-100` → Sefer Taharah / Hilchos Metamei Mishkav u'Moshav — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Metamei Mishkav u'Moshav by bullet similarity (score 0.21) — review
- `aseh-96` → Sefer Taharah / Hilchos She'ar Avos HaTumos — no Mishneh Torah link in Sefaria link graph; placed in Hilchos She'ar Avos HaTumos by bullet similarity (score 0.21) — review
- `aseh-216` → Sefer Nashim / Hilchos Yibum va'Chalitzah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Yibum va'Chalitzah by bullet similarity (score 0.21) — review
- `lo-saaseh-249` → Sefer Hafla'ah / Hilchos Shevuos — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Shevuos by bullet similarity (score 0.21) — overrode draft capacity on a much stronger match — review
- `lo-saaseh-235` → Sefer Mishpatim / Hilchos Malveh v'Loveh — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Malveh v'Loveh by bullet similarity (score 0.20) — review
- `lo-saaseh-139` → Sefer Avodah / Hilchos Ma'aseh HaKorbanos — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aseh HaKorbanos by bullet similarity (score 0.19) — review
- `lo-saaseh-188` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.14) — review
- `lo-saaseh-192` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.18) — review
- `lo-saaseh-132` → Sefer Avodah / Hilchos Pesulei HaMukdashin — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Pesulei HaMukdashin by bullet similarity (score 0.18) — review
- `lo-saaseh-327` → Sefer Zemanim / Hilchos Yom Tov — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Yom Tov by bullet similarity (score 0.13) — review
- `lo-saaseh-189` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.13) — review
- `lo-saaseh-190` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.13) — review
- `aseh-13` → Sefer Ahavah / Hilchos Tefillin, Mezuzah, v'Sefer Torah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Tefillin, Mezuzah, v'Sefer Torah by bullet similarity (score 0.18) — review
- `aseh-40` → Sefer Avodah / Hilchos Temidin u'Musafin — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Temidin u'Musafin by bullet similarity (score 0.16) — review
- `lo-saaseh-346` → Sefer Nashim / Hilchos Ishus — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ishus by bullet similarity (score 0.13) — review
- `aseh-94` → Sefer Avodah / Hilchos Pesulei HaMukdashin — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Pesulei HaMukdashin by bullet similarity (score 0.17) — review
- `aseh-71` → Sefer Korbanos / Hilchos Shegagos — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Shegagos by bullet similarity (score 0.17) — review
- `aseh-90` → Sefer Avodah / Hilchos Temidin u'Musafin — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Temidin u'Musafin by bullet similarity (score 0.06) — review
- `aseh-248` → Sefer Hafla'ah / Hilchos Nedarim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Nedarim by bullet similarity (score 0.17) — review
- `lo-saaseh-193` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.07) — review
- `lo-saaseh-232` → Sefer Zera'im / Hilchos Matnos Aniyim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Matnos Aniyim by bullet similarity (score 0.16) — review
- `aseh-114` → Sefer Zera'im / Hilchos Matnos Aniyim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Matnos Aniyim by bullet similarity (score 0.10) — review
- `aseh-150` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.16) — review
- `lo-saaseh-182` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.16) — review
- `aseh-245` → Sefer Kinyan / Hilchos Mechirah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Mechirah by bullet similarity (score 0.15) — review
- `lo-saaseh-158` → Sefer Kedushah / Hilchos Issurei Biah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Issurei Biah by bullet similarity (score 0.12) — review
- `aseh-120` → Sefer Zera'im / Hilchos Matnos Aniyim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Matnos Aniyim by bullet similarity (score 0.13) — review
- `lo-saaseh-343` → Sefer Kedushah / Hilchos Issurei Biah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Issurei Biah by bullet similarity (score 0.15) — review
- `lo-saaseh-262` → Sefer Hafla'ah / Hilchos Nedarim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Nedarim by bullet similarity (score 0.09) — review
- `lo-saaseh-312` → Sefer Shoftim / Hilchos Mamrim — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Mamrim by bullet similarity (score 0.14) — review
- `lo-saaseh-292` → Sefer Nezikin / Hilchos Rotzeach u'Shmiras Nefesh — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Rotzeach u'Shmiras Nefesh by bullet similarity (score 0.14) — review
- `aseh-27` → Sefer Hafla'ah / Hilchos Erachin — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Erachin by bullet similarity (score 0.05) — review
- `lo-saaseh-153` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.07) — review
- `lo-saaseh-187` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.14) — review
- `lo-saaseh-176` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.07) — review
- `aseh-106` → Sefer Taharah / Hilchos Metamei Mishkav u'Moshav — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Metamei Mishkav u'Moshav by bullet similarity (score 0.14) — review
- `lo-saaseh-180` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.11) — review
- `lo-saaseh-351` → Sefer Kedushah / Hilchos Issurei Biah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Issurei Biah by bullet similarity (score 0.06) — review
- `lo-saaseh-295` → Sefer Nezikin / Hilchos Rotzeach u'Shmiras Nefesh — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Rotzeach u'Shmiras Nefesh by bullet similarity (score 0.14) — review
- `lo-saaseh-271` → Sefer Nezikin / Hilchos Geneivah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Geneivah by bullet similarity (score 0.12) — review
- `aseh-242` → Sefer Mishpatim / Hilchos Sheilah u'Pikadon — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Sheilah u'Pikadon by bullet similarity (score 0.06) — review
- `aseh-194` → Sefer Nezikin / Hilchos Gezeilah v'Avedah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Gezeilah v'Avedah by bullet similarity (score 0.11) — review
- `aseh-195` → Sefer Nezikin / Hilchos Rotzeach u'Shmiras Nefesh — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Rotzeach u'Shmiras Nefesh by bullet similarity (score 0.00) — review
- `lo-saaseh-175` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.11) — review
- `lo-saaseh-183` → Sefer Kedushah / Hilchos Ma'akhalos Assuros — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'akhalos Assuros by bullet similarity (score 0.11) — review
- `aseh-131` → Sefer Zera'im / Hilchos Ma'aser Sheni v'Neta Reva'i — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Ma'aser Sheni v'Neta Reva'i by bullet similarity (score 0.10) — review
- `aseh-181` → Sefer Avodah / Hilchos K'lei HaMikdash — no Mishneh Torah link in Sefaria link graph; placed in Hilchos K'lei HaMikdash by bullet similarity (score 0.03) — review
- `lo-saaseh-296` → Sefer Nezikin / Hilchos Rotzeach u'Shmiras Nefesh — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Rotzeach u'Shmiras Nefesh by bullet similarity (score 0.08) — review
- `lo-saaseh-244` → Sefer Nezikin / Hilchos Geneivah — no Mishneh Torah link in Sefaria link graph; placed in Hilchos Geneivah by bullet similarity (score 0.06) — review
- `aseh-21` → Sefer Avodah / Hilchos Beis HaBechirah — multiple Mishneh Torah links ['The Chosen Temple', 'Prayer and the Priestly Blessing']; placed in Hilchos Beis HaBechirah by capacity/similarity (score 0.14) — review
- `aseh-28` → Sefer Avodah / Hilchos Temidin u'Musafin — multiple Mishneh Torah links ['Daily Offerings and Additional Offerings', 'Vessels of the Sanctuary and Those Who Serve Therein']; placed in Hilchos Temidin u'Musafin by capacity/similarity (score 0.19) — review
- `aseh-32` → Sefer Avodah / Hilchos K'lei HaMikdash — multiple Mishneh Torah links ['Vessels of the Sanctuary and Those Who Serve Therein', 'Prayer and the Priestly Blessing']; placed in Hilchos K'lei HaMikdash by capacity/similarity (score 0.08) — review
- `aseh-95` → Sefer Hafla'ah / Hilchos Nedarim — multiple Mishneh Torah links ['Vows', 'Oaths']; placed in Hilchos Nedarim by capacity/similarity (score 0.18) — review
- `aseh-127` → Sefer Zera'im / Hilchos Ma'aser — multiple Mishneh Torah links ["Second Tithes and Fourth Year's Fruit", 'Tithes']; placed in Hilchos Ma'aser by capacity/similarity (score 0.17) — review
- `aseh-175` → Sefer Shoftim / Hilchos Sanhedrin — multiple Mishneh Torah links ['The Sanhedrin and the Penalties within Their Jurisdiction', 'Rebels']; placed in Hilchos Sanhedrin by capacity/similarity (score 0.09) — review
- `aseh-189` → Sefer Shoftim / Hilchos Melachim u'Milchamoteihem — multiple Mishneh Torah links ['Kings and Wars', 'Reading the Shema']; placed in Hilchos Melachim u'Milchamoteihem by capacity/similarity (score 0.12) — review
- `aseh-215` → Sefer Ahavah / Hilchos Milah — multiple Mishneh Torah links ['Forbidden Intercourse', 'Circumcision']; placed in Hilchos Milah by capacity/similarity (score 0.15) — review
- `lo-saaseh-48` → Sefer HaMadda / Hilchos Avodah Zarah — multiple Mishneh Torah links ['Foreign Worship and Customs of the Nations', 'Kings and Wars']; placed in Hilchos Avodah Zarah by capacity/similarity (score 0.05) — review
- `lo-saaseh-92` → Sefer Avodah / Hilchos Issurei HaMizbe'ach — multiple Mishneh Torah links ['Things Forbidden on the Altar', 'Admission into the Sanctuary']; placed in Hilchos Issurei HaMizbe'ach by capacity/similarity (score 0.16) — review
- `lo-saaseh-93` → Sefer Avodah / Hilchos Issurei HaMizbe'ach — multiple Mishneh Torah links ['Things Forbidden on the Altar', 'Admission into the Sanctuary']; placed in Hilchos Issurei HaMizbe'ach by capacity/similarity (score 0.15) — review
- `lo-saaseh-94` → Sefer Avodah / Hilchos Issurei HaMizbe'ach — multiple Mishneh Torah links ['Things Forbidden on the Altar', 'Admission into the Sanctuary']; placed in Hilchos Issurei HaMizbe'ach by capacity/similarity (score 0.14) — review
- `lo-saaseh-107` → Sefer Korbanos / Hilchos Temurah — multiple Mishneh Torah links ['Substitution', 'Gifts to the Poor']; placed in Hilchos Temurah by capacity/similarity (score 0.24) — review
- `lo-saaseh-148` → Sefer Avodah / Hilchos Ma'aseh HaKorbanos — multiple Mishneh Torah links ['Sacrificial Procedure', 'Heave Offerings']; placed in Hilchos Ma'aseh HaKorbanos by capacity/similarity (score 0.10) — review
- `lo-saaseh-315` → Sefer Shoftim / Hilchos Sanhedrin — multiple Mishneh Torah links ['Foreign Worship and Customs of the Nations', 'The Sanhedrin and the Penalties within Their Jurisdiction']; placed in Hilchos Sanhedrin by capacity/similarity (score 0.10) — review

## Appendix E — Yad capacity conflicts

Placements (from Sefaria links, or a fallback override) that exceed the
inherited draft's per-hilchos count for that polarity. The source-based
placement was kept; the conflict itself is the flag.

- `lo-saaseh-303` — link-based placements in Hilchos Chovel u'Mazik exceed the draft's per-hilchos count for lo-saaseh (capacity conflict — draft count may be wrong, or a link points to a secondary location)
- `aseh-21` — link-based placements in Hilchos Beis HaBechirah exceed the draft's per-hilchos count for aseh (capacity conflict — draft count may be wrong, or a link points to a secondary location)
- `lo-saaseh-249` — link-based placements in Hilchos Shevuos exceed the draft's per-hilchos count for lo-saaseh (capacity conflict — draft count may be wrong, or a link points to a secondary location)

---

## Erratum (2026-11-30)

The per-sefer accounting above attributes part of the Sefer 5 (Kedushah)
−1 / Sefer 6 (Hafla'ah) +1 deviation to lo-saaseh-157 ("not to violate a
vow"). That attribution is wrong: lo-saaseh-157's placement dispute
(Hilchos Shevuos vs Hilchos Nedarim) is a move *within* Sefer Hafla'ah
and cannot change any sefer total. The correct accounting, per
crosscheck/CROSSCHECK.md §5: the Hafla'ah +1 is aseh-248 alone (placed in
Nedarim instead of Nachalos), and the Kedushah −1 is lo-saaseh-346 alone
(the niddah prohibition, placed in Hilchos Ishus instead of Issurei
Biah). All deviations were resolved by the 12 placement moves applied in
mitzvot-canonical-v2.json (see AMENDMENTS-APPLIED.md); the original text
above is preserved unchanged as the Step 1 record.
