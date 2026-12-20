# Kinyan Taryag — Step 2 Report: mesechtos↔Taryag mapping re-verified

**Date:** 2026-11-30 · **Scope:** re-verify every entry of the draft mesechtos↔Taryag mapping
(`mesechtos-taryag-mapping__1__0_quc6.md`) against the verified Step 1 dataset
(`step1/data/mitzvot-canonical-v2.json`). Mechanical corrections were applied to the new
`step2/mesechtos-taryag-mapping-v2.md`; judgment questions were **not** silently changed —
they are flagged ⚑J1–⚑J3 in the mapping and detailed in §5 below. No input file was modified.

**Method:** every entry line was parsed into atomic (Chinuch #, Rambam #, polarity) pairs and
checked against v2: (a) the Rambam record exists with the labeled polarity; (b) its verified
Chinuch pairing in v2 equals the draft's Chinuch #; (c) the draft description was compared with
the v2 record (Chinuch title / Mishneh Torah intro / pasuk). Low-token-overlap descriptions
(46 pairs, mostly transliterated shorthand like "Birkas HaMazon") were individually spot-checked
and their pasuk citations cross-checked — no clear description mismatches among them.
The draft's own correction log was re-checked, not trusted (§3).

## Totals

| | Count |
|---|---|
| Mesechtos covered | 63 (identical list in draft and v2 mapping) |
| Entry lines parsed | 306 |
| Atomic Ch/Rm pairs audited (draft form) | 333 |
| Prose references audited separately | 8 sites (Eruvin, Eduyos, Middos, Tevul Yom, Machshirin, Uktzin, Keilim cross-ref, Kiddushin tangential ranges) |
| **Confirmed as-is** | **277 entry lines** |
| **Corrected** | **29 entry lines** |
| — impossible number | 3 |
| — polarity swap | 1 (also a dual-number resolution) |
| — pairing mismatch | 20 (17 Rambam-side, 3 Chinuch-side) |
| — dual/range resolution | 5 (+ the polarity line = 6) |
| — description mismatch | 1 (the polarity line; see §2.2) |
| Judgment flags (left in place, marked ⚑) | 3 |

**Final verification (`step2/verify_mapping.py`): PASS** — 336 atomic pairs in the corrected
mapping, every Rambam ref resolves to a real record with matching polarity, every Chinuch
pairing equals v2's pairing, 63/63 mesechtos. (336 = 333 draft pairs + 2 from expanding the
Bava Metzia prose pair + 1 from splitting the ribbis line.)

## §1 The headline patterns

1. **A systematic wrong-number block in Seder Nashim.** The draft's aseh numbers for
   Yevamos/Kesubos/Nedarim/Sotah/Gittin/Kiddushin (Rm 70, 74, 77, 80, 81, 203, 206) are not
   typos of each other — they are a coherent block from a different enumeration. Every one is
   corrected below from the v2 record that holds the draft's Chinuch # and matches its
   description and pasuk exactly.
2. **The Yom Tov work-prohibition rotation (Yoma/Sukkah).** The draft numbered these three
   lavin in *Hakdamah* (Mishneh Torah introduction) order — Yom Kippur first. The project
   convention (Step 1) is *Sefer HaMitzvos* numbering, where the order is Sukkot day 1 (327),
   Shemini Atzeret (328), Yom Kippur (329) — confirmed directly from the frozen Sefer
   HaMitzvos text (Warsaw 1883 / Sefaria English, segments 327–329) and by v2's verified
   Chinuch pairings. The draft's other Zemanim numbers (Pesach 323/324, Rosh Hashanah 326,
   Shabbos 320–322) already follow Sefer HaMitzvos, so these three were corrected. See §6.1
   for a related defect found inside v2 itself.
3. **Clusters the draft lumped under one Chinuch #.** The Chinuch splits several clusters the
   draft compressed (blemished offerings, piggul/notar, unclean species, shemittah rest).
   These are now expanded to the full per-Rambam Chinuch pairings from v2.

## §2 Full correction list (with v2 evidence)

### §2.1 Impossible numbers (3)

| Mesechta | Draft | Corrected | v2 evidence |
|---|---|---|---|
| Nazir | Ch 374 · Rm **593** עשה — letting the hair grow | Rm **92** | aseh-92, Ch 374: "For a Nazirite to grow his hair long, as [Numbers 6:5]…" |
| Nazir | Ch 377 · Rm **597** עשה — shaving + offerings at completion | Rm **93** | aseh-93, Ch 377: "For a Nazarite to shave his hair when bringing his sacrifices at the conclusion of his term…" |
| Kesubos | Ch 61/557 · Rm **300–302** עשה — seducer/violator | Rm **220/218** | aseh-220, Ch 61: "To carry out the judgment concerning a seducer, fining him fifty shekels…" (Exodus 22:15); aseh-218, Ch 557: "For a rapist to marry the woman he raped, as [Deuteronomy 22:29]…" (aseh numbers cap at 248; 300–302 cannot exist and are off-topic in the lo-saaseh series too) |

### §2.2 Polarity swap + description mismatch (1 line, split into 2)

| Mesechta | Draft | Corrected | v2 evidence |
|---|---|---|---|
| Bava Metzia | Ch 343 · Rm 235/237 **עשה** — "the prohibition on lending/facilitating a loan at interest" (self-contradictory: an aseh label on a prohibition, citing two pesukim belonging to two different lavin) | **Ch 343 · Rm 235 לא תעשה** — not to lend at interest to a fellow Jew (Vayikra 25:37); **Ch 68 · Rm 237 לא תעשה** — not to intermediate/facilitate an interest loan (Shemot 22:24) | lo-saaseh-235, Ch 343: "Not to lend at interest to a Jew, as [Leviticus 25:37]…"; lo-saaseh-237, Ch 68: "Not to intermediate between the borrower and lender when interest is involved…" (Exodus 22:24) |

### §2.3 Pairing mismatches — Rambam number corrected (17 lines)

The draft's Chinuch #, description and pasuk were right; the Rm number pointed at an
unrelated record. Evidence = the v2 record holding the draft's Chinuch #.

| Mesechta | Draft → Corrected | v2 evidence |
|---|---|---|
| Yevamos | Ch 598 · Rm 80 → **216** (Yibum) | aseh-216, Ch 598: "To marry the widow of one's brother who died childless, as [Deuteronomy 25:5]…" (Rm 80 in v2 is pidyon haben, Ch 392) |
| Yevamos | Ch 599 · Rm 81 → **217** (Chalitzah) | aseh-217, Ch 599: "To remove the yavam's shoe…, as [Deuteronomy 25:9]…" |
| Kesubos | Ch 552 · Rm 70 → **213** (Kiddushin) | aseh-213, Ch 552: "To have sexual relations [only within] marriage, as [Deuteronomy 24:1]…" |
| Kiddushin | Ch 552 · Rm 70 → **213** (same entry, process-side) | same record |
| Nedarim | Ch 575 · Rm 203 → **94** (fulfilling one's utterance) | aseh-94, Ch 575: "For a person to fulfill any [promise] which he utters…, as [Deuteronomy 23:24]…" |
| Nedarim | Ch 406 · Rm 206 → **95** (annulment of vows) | aseh-95, Ch 406: "To carry out the laws regarding the nullification of vows…" (Rm 206 in v2 is *ahavas Yisrael*, Ch 243) |
| Sotah | Ch 365 · Rm 74 → **223** (sotah procedure) | aseh-223, Ch 365: "To carry out the [procedure] prescribed for a sotah, as [Numbers 5:30]…" |
| Gittin | Ch 579 · Rm 77 → **222** (divorce by get) | aseh-222, Ch 579: "To divorce with a get, as [Deuteronomy 24:1]…" |
| Zavim | Ch 179 · Rm 75 → **74** (zav's offering) | aseh-74, Ch 179: "For a zav to offer a sacrifice when he becomes purified…, as [Leviticus 15:13]…" |
| Zavim | Ch 183 · Rm 77 → **75** (zavah's offering) | aseh-75, Ch 183: "For a zavah to offer a sacrifice when she becomes purified…, as [Leviticus 15:28]…" (Rm 77 in v2 is the metzora's offering, Ch 176) |
| Tamid | Ch 133 · Rm 82 → **81** (not to extinguish the Altar's fire) | lo-saaseh-81, Ch 133: "Not to extinguish the fire of the altar, as [Leviticus 6:6]…" — Rm 82 in v2 is the golden-altar incense lav (Ch 104, Exodus 30:9). See §3: this overturns the draft's own correction-log claim. |
| Shevuos | Ch 225 · Rm 247 → **248** (denial of a claim) | lo-saaseh-248, Ch 225: "Not to deny [a just claim], as [Leviticus 19:11]…" |
| Shevuos | Ch 226 · Rm 248 → **249** (swearing in denial) | lo-saaseh-249, Ch 226: "Not to swear falsely in denying a monetary [obligation]…" |
| Shevuos | Ch 227 · Rm 249 → **61** (not to swear falsely) | lo-saaseh-61, Ch 227: "Not to violate an oath, as [Leviticus 19:12]…" — note: this makes the entry identical to the mesechta's own "Shared with Nedarim" line; both were kept, as drafted. |
| Yoma | Ch 315 · Rm 327 → **329** (not to work on Yom Kippur) | lo-saaseh-329: Sefer HaMitzvos text "He prohibited doing work on Yom Kippur" (frozen source segment 329); verified Chinuch pairing 315 ("To not do work on the tenth of Tishrei"). See §1 pattern 2 and §6.1. |
| Sukkah | Ch 319/323 · Rm 328/329 → **327/328** (1st/8th day work) | lo-saaseh-327 ↔ Ch 319 ("first day of Sukkot"); lo-saaseh-328 ↔ Ch 323 ("Shemini Atseret"); frozen Sefer HaMitzvos segments 327/328 agree. |
| Bava Metzia (prose pair) | "Ch 540/541 · Rm 203" for the loading mitzvah → **Ch 541 · Rm 203 עשה** (loading) **and Ch 540 · Rm 270 לא תעשה** (not to leave the animal fallen) | aseh-203, Ch 541: "To [help a colleague] load a burden unto a beast, as [Deuteronomy 22:4]…"; lo-saaseh-270, Ch 540: "Not to leave an animal fallen under its load on the road, as [Deuteronomy 22:4]…" — Ch 540 never pairs with Rm 203. |

### §2.4 Pairing mismatches — Chinuch number corrected (3 lines)

| Mesechta | Draft → Corrected | v2 evidence |
|---|---|---|
| Sheviit | Ch **477** · Rm 141 עשה (Shmitat Kesafim) → Ch **475** | aseh-141, Ch 475: "To remit all financial [obligations] in the seventh year, as [Deuteronomy 15:2]…" — the draft had the two Shmitah Chinuch numbers swapped between this entry and the next. |
| Sheviit | Ch **475** · Rm 230 לא תעשה (not to demand repayment) → Ch **477** | lo-saaseh-230, Ch 477: "Not to demand the repayment of a loan after the seventh year has passed, as [Deuteronomy 15:2]…" |
| Nazir | Ch **375/376** · Rm 207/208 → Ch **376/375** | lo-saaseh-207 (contact with a corpse, Bamidbar 6:7) ↔ Ch 376; lo-saaseh-208 (entering a roofed space with a corpse) ↔ Ch 375. The draft's description order follows the Rm order, so the Chinuch list is what had to flip. |

### §2.5 Dual/range resolutions (6 lines)

| Mesechta | Draft → Corrected | v2 evidence |
|---|---|---|
| Sheviit | Ch 84 · Rm **134/135** → **Ch 84/112 · Rm 134/135** | aseh-134 ↔ Ch 84 ("To let the land lie fallow…", Shemot 23:11); aseh-135 ↔ Ch 112 ("To refrain from agricultural work [in the seventh year]…", Shemot 34:21). The Chinuch counts the two rest aspects separately; the draft gave both Rambam numbers but only one Chinuch #. |
| Yevamos | Ch 188–206 · Rm **330–345** (approx.) → Rm **330–345, 351–353** | Set-exact in v2: the 19 Chinuch simanim 188–206 map bijectively onto Rambam lavin {330–345, 351, 352, 353} (e.g. Ch 188 ↔ lo-353, Ch 189 ↔ lo-351, Ch 199 ↔ lo-352). Internal order is non-sequential, so "(approx. range)" is retained. |
| Zevachim | Ch 285 · Rm **91–97** → **Ch 285/289/288/290/494/292/287 · Rm 91/92/93/94/95/96/97** | v2 pairings for lo-91…97 respectively: 285 (consecrate), 289 (slaughter), 288 (sprinkle), 290 (burn portions), 494 (temporary blemish), 292 (blemish from a gentile), 287 (inflict a blemish). Only the first carried Ch 285. |
| Zevachim | Ch **143** · Rm **129–132** → **Ch 167/145/215/144 · Rm 129/130/131/132** | lo-129 ↔ Ch 167 (impure person eating kodshim), lo-130 ↔ Ch 145 (impure kodshim eaten), lo-131 ↔ Ch 215 (notar), lo-132 ↔ Ch 144 (piggul). Draft's Ch 143 is a different mitzvah entirely — aseh-91, burning notar. (One wording cleanup in the same line: the draft's garbled "sacrifices/sinner that became impure" → "sacrifices that became impure".) |
| Chullin | Ch 154 · Rm **172–179** → **Ch 154/156/157/471/162/165/163/164 · Rm 172/173/174/175/176/177/178/179** | v2 pairings for lo-172…179 respectively: 154 (animals), 156 (fish), 157 (birds), 471 (flying insects), 162 (land insects), 165 (creeping things), 163 (worms in produce), 164 (water swarmers). Only the first carried Ch 154. |
| Bava Metzia | ribbis line — see §2.2 (dual numbers resolved by the split). | |

## §3 Draft correction-log claims — re-checked

| Draft log claim | Verdict |
|---|---|
| Eglah Arufah corrected to **Rm Aseh 181** (Sotah, tangential) | **Sustained.** aseh-181 ↔ Ch 530, Devarim 21:4. (Its placement under Sotah is a separate judgment flag, §5 J1.) |
| Rm Aseh 236 = **Ch 49** (Bava Kamma, injury penalties) | **Sustained.** aseh-236 ↔ Ch 49. |
| Tamid "not to extinguish the fire" = **Rm Lo Saaseh 82** | **NOT sustained** against v2. lo-saaseh-81 ↔ Ch 133 is the fire lav (Vayikra 6:6); lo-saaseh-82 is the golden-altar incense lav (Ch 104). Mapping corrected to 81 (§2.3). The log's source was a secondary list; the verified dataset + frozen Sefer HaMitzvos text govern. |
| Header note: "Levites must not give inferior terumat maaser" is not one of the 365 (lav haba mikllal aseh, excluded) — entry removed | **Sustained.** v2 contains no such record; the nearest records (aseh-129 terumat maaser, Ch 396; lo-saaseh-153 tevel, Ch 284) are different mitzvos. |
| TO-DO: full re-check pass | **Done** — this report; the item is marked complete in the v2 mapping. (The Shorashim-JSON TO-DO is outside Step 2 scope and remains open.) |

## §4 Other checks

- **Prose references** (no entry-format numbers): Eruvin's underlying pair (Ch 85 · Rm 154;
  Ch 24 · Rm 321), Eduyos' testimony pair (Ch 122 · Rm 178; Ch 463 · Rm 179), Middos
  (Ch 95 · Rm 20, building the Sanctuary — aseh-20 ↔ Ch 95), Tevul Yom (Ch 175 · Rm 109),
  Machshirin/Uktzin/Keilim framework (Ch 160 · Rm 98 — aseh-98 ↔ Ch 160, impurity of foods),
  Kiddushin tangential Chinuch ranges 266–268 (kohen marriages — match Yevamos entries) and
  42–46 (eved ivri cluster: aseh-232/233/234, lo-261/262 — topics confirmed). All verified.
- **Pasuk citations:** cross-checked against v2 for pairing-confirmed entries. 19 divergences,
  all alternate valid sources rather than errors — the draft often follows the Chinuch's
  citation where v2's `pasuk_ref` follows the Hakdamah line (e.g. Leket: draft Vayikra 19:9–10,
  v2 Vayikra 23:22; Yom Kippur fast: draft 23:27, v2 16:29). No citation was changed.
  One exception worth noting: Bava Basra ona'ah (aseh-245) — here the *draft's* citation
  (Vayikra 25:14) is the correct one and v2's `pasuk_ref_en` ("Leviticus 22:14") appears to be
  a dataset field quirk (see §6.2).
- **The orphan pair** (`divergences.json`: Chinuch 487 / lo-saaseh-148) does not arise
  anywhere in the mapping — no mesechta entry cites either side of it. (The mapping's
  "Rm 148" in Chullin is aseh-148, sending away the mother bird — unrelated.)
- **Derabbanan / non-mitzvah flags preserved:** Demai, Eruvin, Megillah, Moed Katan, Yadayim
  (derabbanan), Avos, Middos, Kinnim (non-mitzvah-cluster) and all similar draft notes are
  carried into the v2 mapping unchanged.

## §5 JUDGMENT FLAGS — left in place in the v2 mapping (marked ⚑)

These are content calls about which mitzvah a mesechta's topic belongs to (or how a source
should be cited), not typos. The draft's values stand; David rules.

- **⚑J1 — Sotah: Eglah Arufah (Ch 530 · Rm 181) listed as "Tangential" under Sotah.**
  Numbers fully verified (aseh-181 ↔ Ch 530). The open call is placement: the draft files it
  under Sotah (both are "procedure following a death/adultery suspicion" tractates, and the
  draft already marks it tangential) and does not list it under Sanhedrin, whose subject —
  courts and capital procedure — arguably owns it. Left as drafted.
- **⚑J2 — Kiddushin tangential note: "Eved Canaani laws (Chinuch 344–348, Vayikra 25:39–46)".**
  The range exists and is topically adjacent, but per v2 the block is mixed: Ch 344–346 are
  *eved ivri* lavin (demeaning work, selling as a slave, oppressive work — lo-257/258/259) and
  only Ch 347–348 are the kenaani side (aseh-235, Canaanite servant serving forever; lo-260,
  a gentile owner oppressing a Hebrew servant). Calling the whole range "Eved Canaani" is the
  draft's simplification. Left as drafted; a one-word fix ("Eved Ivri/Kenaani laws") is
  available if David wants it.
- **⚑J3 — Sanhedrin: "a relative may not testify" (Ch 589 · Rm 287) cites Devarim 19:18.**
  Numbers verified (lo-saaseh-287 ↔ Ch 589). The citation is the call: 19:18 belongs to the
  witness-investigation context (it is aseh-179's pasuk, Ch 463, listed two entries above),
  while the Rambam's stated source for invalidating relatives' testimony is Devarim 24:16
  (which is v2's `pasuk_ref` for this record). The draft may be following the Chinuch's
  framing. Left as drafted.

## §6 Findings about the v2 dataset itself (for a future Step 1 errata pass — not fixed here)

Step 2's mandate was the mapping, but verification surfaced three field-level defects inside
`mitzvot-canonical-v2.json`, reported here so they are not lost:

1. **lo-saaseh-327/328/329 — `mishneh_torah_intro` and `pasuk_ref` fields follow Hakdamah
   order, not Sefer HaMitzvos order.** The records' `description` (Sefer HaMitzvos text) and
   verified Chinuch pairings are correct (327 = Sukkot day 1, 328 = Shemini Atzeret,
   329 = Yom Kippur), but their intro/pasuk fields are rotated (lo-327 carries Yom Kippur's
   intro and pasuk Vayikra 23:28, etc.). Anyone reading only the intro field of these three
   records will misidentify them — this is exactly how the draft's Yoma/Sukkah numbers went
   wrong. (Aseh-17/18, already noted in Step 1, is the same phenomenon.)
2. **lo-saaseh-295/296 — `pasuk_ref` values appear swapped** relative to their descriptions
   (295 carries Bamidbar 35:31 in its description but 35:32 in `pasuk_ref`, and vice versa).
   Chinuch pairings (412/413) are unaffected; the Makkos entries verified correctly.
3. **aseh-245 — `pasuk_ref_en` reads "Leviticus 22:14"** where the mitzvah (ona'ah) and its
   own description cite Vayikra 25:14.

## Files

- `step2/mesechtos-taryag-mapping-v2.md` — corrected mapping (draft format/organization,
  all 63 mesechtos, derabbanan/non-mitzvah flags preserved, ⚑ markers on judgment flags).
- `step2/STEP2-REPORT.md` — this report.
- `step2/verify_mapping.py` — mechanical re-check of the corrected mapping vs v2 (**PASS**,
  336 pairs, 0 failures).
- `step2/analyze.py`, `step2/audit.json`, `step2/build_v2.py` — working audit trail
  (parser/audit of the draft; the asserted correction table used to build the v2 mapping).
