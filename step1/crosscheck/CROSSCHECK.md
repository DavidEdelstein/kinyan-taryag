# Kinyan Taryag — Step 1 Cross-Check

**Date:** 2026-11-30 · **Scope:** adjudicate every open revise point from Step 1 (`step1/REPORT.md`)
against independent listings, and classify each item. **The canonical dataset was NOT modified.**
Everything below is a *proposed* amendment with its evidence, for David's item-by-item approval.

**Method rule (followed strictly):** every verdict carries a verbatim quote or exact listing line
from a frozen cross-check source (`crosscheck/sources/`, see `SOURCES.md`). No quote, no verdict.
Where editions number differently, both numbers are recorded and neither is declared "wrong."

**Witnesses used:** Mechon Mamre's Hakdamah to the Mishneh Torah (the Rambam's own per-hilchos
enumeration — the placement witness); HaMichlol's Chinuch↔Rambam concordance (Frankfurt Chinuch
numbering — the Chinuch witness); OU Torah's Taryag project; Chabad.org's 613 list (Yad order);
the Jewish Books Chinuch key (titles). Fetch failures (Chabad/HaMichlol raw HTML are
Cloudflare-blocked; Wikisource rate-limits) are recorded in `SOURCES.md` and were never treated
as evidence.

## Headline results

| Open item | Result |
|---|---|
| 51 unmatched Chinuch records (REPORT App. A/B) | **All 51 resolved — all 51 are matcher misses (AMEND: add the siman).** No edition-numbering differences among them, and none is a genuine counting difference. 43 simanim were simply unheld; 8 were being held by a wrong record (see corrections) |
| Existing Chinuch matches (full audit, beyond the tasked scope) | **20 corrections proposed**, incl. one removal: the audit re-checked all 562 matched records against the concordance, not just the flagged ones. 542 matched records are confirmed as-is |
| Genuine Chinuch↔Rambam counting difference | **Exactly one:** Chinuch 487 has no Rambam counterpart, and Rambam lo-saaseh-148 has no Chinuch counterpart (§3) |
| 6 link-vs-similarity disagreements (App. C) | **All 6 CONFIRMED for the Sefaria-link side** — the similarity match was wrong in all six (§4) |
| Yad placement disputes | **All 4 named disputes are AMEND.** The audit then traced the full chain: **12 placement moves** in total, after which **all 83 hilchos counts and all 14 sefer totals match the Rambam's Hakdamah exactly** (simulation-verified, §5) |
| UNRESOLVED | **None.** Every tasked item received a verdict with quoted evidence |

After all proposed Chinuch amendments are applied (simulation): **612 of 613 records carry a
Chinuch siman; every siman 1–613 is held exactly once except 487 (none exists); the only record
without a Chinuch is lo-saaseh-148** — the one mitzvah the Chinuch omitted.

---

## §1 The 51 unmatched Chinuch records — all matcher misses (AMEND)

Each record below gets the Chinuch siman shown. Evidence is the HaMichlol concordance row,
verbatim (Frankfurt numbering). Rows marked †: the siman is currently held by a wrong record —
the paired correction is in §2, and the two amendments must be applied together.

| Record | Proposed Chinuch siman | HaMichlol row, verbatim (Frankfurt numbering) |
|---|---|---|
| aseh-120 | 216 | רטז מצוות הותרת פאה בגידולי קרקע פאת השדה עשה קכ |
| aseh-123 | 220 | רכ מצוות הותרת עוללות בגידולי קרקע עוללות עשה קכג |
| aseh-127 | 395 | שצה מצוות הפרשת מעשר ראשון עשה קכז |
| aseh-135 | 112 | קיב מצוות שביתה מעבודת קרקע בשנת השמיטה שמיטה, מלאכות שביעית פד, קיב, שכו-שכט עשה קלה |
| aseh-152 | 155 | קנה מצוות בדיקת סימני דגים עשה קנב |
| aseh-154 | 85 | פה מצוות שביתה בשבת שבת, ל"ט אבות מלאכה עשה קנד |
| aseh-159 | 297 | רצז מצוות שביתה ביום הראשון של פסח יום טוב, פסח עשה קנט |
| aseh-160 | 300 | ש מצוות שביתה ביום השביעי של פסח יום טוב, שביעי של פסח עשה קס |
| aseh-164 | 313 | שיג מצוות התענות ביום הכיפורים חמשת העינויים שיג, שטו-שיז עשה קסד |
| aseh-165 | 317 | שיז מצוות שביתה ביום הכיפורים יום טוב עשה קסה |
| aseh-167 | 321 | שכא מצוות שביתה בשמיני עצרת יום טוב, שמיני עצרת עשה קסז |
| aseh-168 | 325 | שכה מצוות ישיבה בסוכה סוכה עשה קסח |
| aseh-180 | 524 | תקכד מצוות עשייה לעדים זוממים כאשר זממו לעשות עד זומם עשה קפ |
| aseh-190 | 527 | תקכז דין מלחמת רשות, וקריאה לשלום מלחמת רשות עשה קצ |
| aseh-195 | 479 | תעט מצוות נתינת צדקה לעני די מחסורו עשה קצה |
| aseh-212 | 1 | א מצוות פרייה ורבייה פרייה ורבייה עשה ריב |
| aseh-215 | 2 | ב מצוות ברית מילה ברית מילה עשה רטו |
| aseh-222 | 579 | תקעט דין גירושין בגט גט עשה רכב |
| aseh-227 | 47 | מז מצוות בית דין: מיתת חנק ארבע מיתות בית דין נ, קיד, רסא, תקנה עשה רכז |
| aseh-239 | 54 | נד דיני גנב גנבה קל, רכד, רכח-רל עשה רלט |
| aseh-245 | 336 | שלו דיני קניינים, מקח וממכר דיני קניינים עשה רמה |
| lo-saaseh-1 | 26 | כו לא להאמין באלוה בלתי ה' לבדו לא יהיה לך #כח, #כט, #פו, #קיא, #ריג לאו א |
| lo-saaseh-2 | 27 | כז איסור עשיית פסל לאדם (ואפילו על ידי אחרים) איסור עשיית פסל כז, לט, ריד לאו ב |
| lo-saaseh-35 | 512 | תקיב איסור חבירת חבר לאו לה |
| lo-saaseh-36 | 513 | תקיג איסור שאלת בעל אוב לאו לו |
| lo-saaseh-37 | 514 | תקיד איסור שאלת ידעוני לאו לז |
| lo-saaseh-43 | 251 | רנא איסור הקפת שער הראש הקפת הראש לאו מג |
| lo-saaseh-60 | 70 | ע איסור קללת אלהים לאו ס |
| lo-saaseh-62 | 30 | ל איסור שבועת שווא שבועת שווא ושבועת שקר ל, רכז לאו סב |
| lo-saaseh-67 | 391 | שצא איסור השבתת שמירת המקדש לאו סז |
| lo-saaseh-85 | 110 | קי איסור עשיית קטורת לשימוש אישי קטורת הסמים קג, קי לאו פה |
| lo-saaseh-87 | 100 | ק איסור הסרת החושן מהאפוד לאו פז |
| lo-saaseh-90 | 186 | קפו איסור שחיטת קדשים מחוץ לעזרת ישראל שחוטי חוץ לאו צ |
| lo-saaseh-110 | 358 | שנח איסור מכירת שדה החרם חרם (מתנות כהונה) לאו קי |
| lo-saaseh-120 | 142 | קמב איסור הותרת בשר קורבנות מעבר לזמן אכילתם נותר לאו קכ |
| lo-saaseh-131 | 215 | רטו איסור אכילת נותר נותר, קורבנות פסולים לאו קלא |
| lo-saaseh-135 | 282 | רפב איסור אכילת תרומה וקודשים לערל מתנות כהונה לאו קלה |
| lo-saaseh-136 | 279 | רעט איסור אכילת תרומה לכהן טמא תשלומי תרומה, תרומות ומעשרות, תרומה גדולה, טומאת כהן לאו קלו |
| lo-saaseh-184 | 148 | קמח איסור אכילת דם איסור אכילת דם לאו קפד |
| lo-saaseh-194 | 111 | קיא איסור הנאה מתקרובת עבודה זרה עבודה זרה, יין נסך כו, כח-כט, פו, קיא, ריג לאו קצד |
| lo-saaseh-211 | 219 | ריט איסור לקיחת לקט בגידולי קרקע לאו ריא |
| lo-saaseh-247 | 228 | רכח איסור עשיקה דיני גנבה וגזילה נד, קל, רכד, רכח-רכט לאו רמז |
| lo-saaseh-270 | 540 | תקמ איסור הנחת בהמה הרובצת תחת משאה פריקה וטעינה (מצווה) לאו רע |
| lo-saaseh-312 | 496 | תצו איסור המריית בית הדין הגדול (לא תסור) לאו שיב |
| lo-saaseh-316 | 71 | עא איסור קללת נשיא לאו שטז |
| lo-saaseh-320 | 32 | לב איסור עשיית מלאכה בשבת שבת, ל"ט אבות מלאכה לאו שכ |
| lo-saaseh-323 | 298 | רצח איסור עשיית מלאכה ביום הראשון של פסח לאו שכג |
| lo-saaseh-327 | 319 | שיט איסור עשיית מלאכה ביום הראשון של סוכות לאו שכז |
| lo-saaseh-329 | 315 | שטו איסור עשיית מלאכה ביום הכיפורים יום טוב, יום הכיפורים שיג, שטו-שיז לאו שכט |
| lo-saaseh-336 | 195 | קצה איסור ביאה על הבת לאו שלו |
| lo-saaseh-348 | 210 | רי איסור זכר לשכב עם בהמה איסור משכב בהמה לאו שמח |
**† Paired corrections required (9 of the 51):** the siman is currently held by a wrong record —
aseh-152 ← 155 (now held by aseh-149), aseh-159 ← 297 (aseh-162), lo-saaseh-120 ← 142
(lo-saaseh-130), lo-saaseh-131 ← 215 (lo-saaseh-148), lo-saaseh-135 ← 282 (lo-saaseh-198),
lo-saaseh-211 ← 219 (lo-saaseh-304), lo-saaseh-316 ← 71 (lo-saaseh-315), lo-saaseh-327 ← 319
(lo-saaseh-328), lo-saaseh-348 ← 210 (lo-saaseh-347). The holder-side fixes are in §2.

---

## §2 Corrections to existing Chinuch matches (AMEND) — 20 records

Found by auditing **all** matched records against the concordance, not only the flagged ones.
In each row the dataset's current siman belongs to a different mitzvah; the proposed siman is the
topic match in both the concordance and the dataset's own Chinuch titles.

| Record | Now | Proposed | Evidence (HaMichlol row, verbatim) |
|---|---|---|---|
| aseh-149 (animal signs) | 155 | **153** | "קנג מצוות בדיקת סימני בהמה וחיה … עשה קמט" — 155 is the fish-signs siman (aseh-152): "קנה מצוות בדיקת סימני דגים עשה קנב" |
| aseh-162 (Shavuot rest) | 297 | **308** | "שח מצוות שביתה בחג השבועות יום טוב, שבועות עשה קסב" — 297 is first-day Pesach rest (aseh-159) |
| aseh-141 (release of debts) | 477 | **475** | "תעה מצוות שמיטת כספים שמיטת כספים עשה קמא" |
| lo-saaseh-230 (pressing a released debt) | 475 | **477** | "תעז איסור תביעת הלוואה שהגיע מועד פרעונה ונשמטה בשמיטה שמיטת כספים לאו ר״ל" |
| lo-saaseh-129 (impure person eating kodashim) | 145 | **167** | "קסז איסור אכילת טמא קודשים טומאה וטהרה, קורבן (יהדות) לאו קכט" — 145 is kodashim that *became* impure (lo-saaseh-130) |
| lo-saaseh-130 (eating kodashim that became impure) | 142 | **145** | "קמה איסור אכילת בשר קודשים שנטמאו טומאה וטהרה קמה-קמו לאו קל" — 142 is leaving meat over (lo-saaseh-120) |
| lo-saaseh-167 (Kohen Gadol entering a corpse's tent) | 271 | **270** | "רע איסור טומאת כהן גדול באהל המת טומאת כהן (כהן גדול) רע-רעא לאו קסז" |
| lo-saaseh-168 (Kohen Gadol becoming impure) | 270 | **271** | "רעא איסור טומאת כהן גדול לקרוביו לאו קסח" |
| lo-saaseh-169 (Levi taking a portion in the Land) | 505 | **504** | "תקד איסור הענקת נחלה לשבט לוי שבט לוי, ערי הלויים, דיני נחלות לאו קסט" |
| lo-saaseh-170 (Levi taking spoils) | 504 | **505** | "תקה איסור הענקת שלל מלחמת כיבוש הארץ לשבט לוי שבט לוי לאו קע" |
| lo-saaseh-189 (new-grain bread) | 323 | **303** | "שג איסור אכילת מאפה מתבואה חדשה איסור חדש שג-שה לאו קפט" — 323 is Shemini Atzeres work (lo-saaseh-328) |
| lo-saaseh-191 (new-grain karmel) | 303 | **305** | "שה איסור אכילת כרמל מתבואה חדשה לאו קצא" (lo-saaseh-190 = 304 was already correct) |
| lo-saaseh-198 (chametz mixtures) | 282 | **12** | "יב איסור אכילת חמץ ותערובתו חמץ, תערובת (הלכה) לאו קצח" — 282 is the uncircumcised eating terumah (lo-saaseh-135) |
| lo-saaseh-304 (revenge) | 219 | **241** | "רמא איסור נקימה לא תיקום ולא תיטור רמא-רמב לאו שד" — 219 is taking the leket (lo-saaseh-211) |
| lo-saaseh-315 (cursing a judge) | 71 | **69** | Chinuch 69 is "סט איסור קללת דיין" (Jewish Books key agrees: שלא לקלל דיין). Note: HaMichlol's own Rambam numeral on the 69 row reads "לאו שטז" — a duplication erratum in the concordance (its 71 row also reads שטז); by topic and by elimination 69 ↔ lo-saaseh-315. 71 is cursing a nasi (lo-saaseh-316) |
| lo-saaseh-328 (Shemini Atzeres work) | 319 | **323** | "שכג איסור עשיית מלאכה בשמיני עצרת יום טוב, שמיני עצרת לאו שכח" — 319 is first-day Sukkot work (lo-saaseh-327): "שיט איסור עשיית מלאכה ביום הראשון של סוכות לאו שכז"; and Yom Kippur work (lo-saaseh-329) takes 315: "שטו איסור עשיית מלאכה ביום הכיפורים … לאו שכט" |
| lo-saaseh-332 (sister, Lev. 18:9) | 196 | **192** | "קצב איסור ביאה על אחות, בת אביו או אמו … לאו שלב" |
| lo-saaseh-333 (father's wife's daughter, Lev. 18:11) | 192 | **196** | "קצו איסור ביאה על אחות, בת אשת אביו … לאו שלג" |
| lo-saaseh-347 (adultery) | 210 | **35** | "לה איסור ניאוף לא תנאף לאו שמז" — 210 is a man lying with an animal (lo-saaseh-348) |
| lo-saaseh-148 (non-kohen eating kodeshei kodshim) | 215 | **none — remove** | Genuine difference; see §3. (215 is eating nosar, lo-saaseh-131) |

---

## §3 The one genuine counting difference: Chinuch 487 ↔ lo-saaseh-148

The Chinuch counts one mitzvah the Rambam does not — **Chinuch 487**, the prohibition on offering
the korban Pesach on a private altar — and in its place omits the Rambam's prohibition on a
non-kohen (zar) eating kodeshei kodshim (Exodus 29:33). This is the *only* point in all 613 where
the two counts genuinely diverge; everything else in this report is a matcher error, a placement
error, or a numbering variant.

> OU Torah, Taryag on Chinuch 487: "This mitzvah is exceptional in that it is the only one in the
> Sefer HaChinuch that is not in the Rambam's Sefer HaMitzvos… he appears to have based this
> mitzvah on an earlier draft of the Rambam's Sefer HaMitzvos. In any event, the Rambam removed
> this mitzvah from his revised list and replaced it with his negative mitzvah #149, a prohibition
> against non-kohanim eating certain sacrifices based on Exodus 29:33."

> HaMichlol, introduction: "חידוש נוסף הוא הוספת מצווה תפ״ז לפי מניין החינוך: איסור הקרבת הפסח
> בבמת יחיד בזמן היתר במות. במקומה החסיר החינוך את איסור אכילת קדשי קדשים לזר, המופיע כלאו קמ״ט
> במניין המצוות של הרמב״ם. ככל הנראה השינוי איננו חידוש של ספר החינוך, אלא מקורו בנוסח מוטעה של
> ספר המצוות שהיה לפני המחבר"

**Verdicts:** Chinuch 487 — **GENUINE-DIFFERENCE** (no Rambam record should ever be matched to
it). lo-saaseh-148 — **AMEND** (remove its false Chinuch 215) **+ GENUINE-DIFFERENCE** (it is the
mitzvah the Chinuch omitted; it should carry no Chinuch number).

**Numbering note (record both, neither is "wrong"):** OU and HaMichlol call the omitted zar
mitzvah "negative mitzvah #149 / לאו קמ״ט", and HaMichlol's concordance row for Chinuch 449
(bikkurim) reads "לאו קמח" (148). In the dataset's numbering (Warsaw Sefer HaMitzvos, agreeing
with Mechon Mamre's Hakdamah list) the order is reversed: **148 = zar** ("שלא יאכל זר בשר קודשי
קודשים, שנאמר ״וזר לא יאכל, כי קודש הם״ (שמות כט,לג)") and **149 = bikkurim** ("שלא יאכל כוהן
ביכורים קודם הנחה בעזרה"). Topic-level identity is unambiguous on both sides; only the numerals
148/149 swap between the editions. Dataset lo-saaseh-149 ↔ Chinuch 449 is therefore **CONFIRMED**
("תמט איסור אכילת ביכורים לכהן לפני הנחתם בעזרה"), with the edition note attached.

---

## §4 The 6 link-vs-similarity disagreements (REPORT App. C) — link side CONFIRMED in all 6

| Record | Sefaria link (dataset) | Similarity rival | Verdict | Evidence (HaMichlol) |
|---|---|---|---|---|
| aseh-17 (king's Sefer Torah) | 503 | 613 | **CONFIRMED — link right** | "תקג (למלך) מצוות כתיבת ונשיאת ספר תורה … עשה יז" |
| aseh-18 (every man's Sefer Torah) | 613 | 503 | **CONFIRMED — link right** | "תריג מצוות כתיבת ספר תורה … עשה יח" |
| aseh-50 (musaf Sukkot) | 320 | 320 went to aseh-168 | **CONFIRMED — link right** | Chinuch 320 ↔ Aseh 50 in the concordance; aseh-168's own siman is 325 (sukkah, §1) |
| aseh-51 (musaf Shemini Atzeres) | 322 | 322 went to aseh-46 | **CONFIRMED — link right** | Chinuch 322 ↔ Aseh 51; aseh-46's dataset siman 307 is independently confirmed by the concordance |
| aseh-104 (dinei zav) | 178 | 178 went to aseh-102 | **CONFIRMED — link right** | "קעח דיני טומאת זב … עשה קד"; aseh-102's dataset siman 172 is independently confirmed |
| aseh-107 (tumas meis) | 398 | 398 went to aseh-106 | **CONFIRMED — link right** | "שצח דין טומאת המת … עשה קז" (supplement rows); aseh-106's dataset siman 182 is independently confirmed |

**Numbering note on aseh-17/18:** the dataset's pairings are correct *within its own numbering*,
but note that the Rambam's Hakdamah list (Mechon Mamre) orders these two the other way:
position 17 = "לכתוב כל איש ספר תורה לעצמו, שנאמר ״כתבו לכם את השירה הזאת״" (general) and
position 18 = "לכתוב המלך ספר תורה לעצמו, יתר על האחד של כל אדם" (king) — the reverse of the
Warsaw Sefer HaMitzvos numbering the dataset follows. Chabad's Yad-ordered list likewise lists
the general obligation first: "82. To write a Sefer Torah—Deuteronomy 31:19" / "83. The king must
have a separate Sefer Torah for himself—Deuteronomy 17:18". Record both numberings; the
*pairings* (king ↔ 503, general ↔ 613) hold in either.

---

## §5 Yad placement disputes — the 4 named disputes, and the full chain of 12 moves

Placement witness: the Rambam's own Hakdamah enumeration (Mechon Mamre, חלוקת הספרים), whose
per-hilchos counts parse to exactly 248 + 365 and whose stated sefer totals are
**75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74** — identical to the "expected" totals
in the Step 1 REPORT (the inherited draft's totals were right; several of its pairings were not).
The dataset deviated in 6 sefarim. All four named disputes are **AMEND**:

| Record | Dataset now | Proposed | Evidence |
|---|---|---|---|
| **aseh-248** (inheritance) | Hafla'ah / Nedarim (fallback, score 0.17) | **Mishpatim / Nachalos** | Mamre: "הלכות נחלות. מצות עשה אחת, והיא דין סדר נחלות." Chabad #539, at the end of the Mishpatim cluster: "Carry out the laws of the order of inheritance—Numbers 27:8" |
| **lo-saaseh-303** (embarrassing others) | Nezikin / Chovel u'Mazik (link to the damages chapter) | **Madda / De'os** | Mamre, De'os פרטן includes "שלא להלבין פנים"; Chovel u'Mazik has exactly one mitzvah: "מצות עשה אחת, והיא דין חובל בחברו או מזיק ממון חברו" — no lav at all. Chabad #17 "Not to embarrass others—Leviticus 19:17" sits inside the De'os cluster |
| **lo-saaseh-157** (breaking one's word) | Hafla'ah / Shevuos (link to Oaths 6) | **Hafla'ah / Nedarim** | Mamre, Nedarim פרטן (3 items) includes "שלא יחל דברו"; Shevuos' 5 items (false oath, vain oath, denying a deposit, oath on denied money, truthful oath) do not. Its Chinuch 407 already pairs correctly: "תז איסור הפרת נדר או שבועה … לאו קנז" |
| **aseh-23** (Levite service) | Avodah / Beis HaBechirah (link to The Chosen Temple 3) | **Avodah / K'lei HaMikdash** | Mamre, K'lei HaMikdash פרטן includes "שיעבוד הלוי במקדש"; Beis HaBechirah's 6 items (build, no hewn altar stones, no steps, reverence, guard, never cease guarding) do not. HaMichlol: "שצד מצוות עבודת הלויים במקדש … עשה כג". Chabad #314: "The Levites must work in the Temple—Numbers 18:23" |

Fixing those four exposed a single rotation chain — each misplaced record was displacing another.
The remaining 8 moves, all **AMEND**, each with its פרטן evidence:

| Record | Dataset now | Proposed | Evidence (Mamre פרטן) |
|---|---|---|---|
| aseh-181 (eglah arufah) | K'lei HaMikdash (fallback 0.03) | **Rotzeach u'Shmiras Nefesh** | Rotzeach פרטן: "לערוף את העגלה בנחל" |
| aseh-195 (tzedakah) | Rotzeach (fallback 0.00) | **Matnos Aniyim** | Matnos Aniyim פרטן: "ליתן צדקה כמיסת יד" |
| aseh-114 (human appraisals) | Matnos Aniyim | **Erachin v'Charamin** | Erachin פרטן, item 1: "לדון בערכי אדם כאשר מפורש בתורה, וזה הוא דין ערכי אדם" |
| aseh-27 (showbread) | Erachin v'Charamin | **Temidin u'Musafin** | Temidin פרטן: "לעשות לחם הפנים". Chabad #381 "To make the show bread—Exodus 25:30" sits in the Temidin cluster |
| aseh-90 (burning impure kodashim) | Temidin u'Musafin | **Pesulei HaMukdashin** | Pesulei פרטן: "לשרוף את הטמא" |
| aseh-94 (keeping one's spoken commitments) | Pesulei HaMukdashin (fallback 0.17) | **Nedarim** | Nedarim פרטן, item 1: "שישמור מוצא שפתיו ויעשה כמו שנדר" |
| lo-saaseh-262 (maidservant's food/clothing/conjugal rights) | Nedarim (fallback 0.09) | **Ishus** | Ishus פרטן: "שלא ימנע שאר כסות ועונה". Chabad #124, in the Ishus cluster: "Not to withhold food, clothing, and sexual relations from your wife—Exodus 21:10". Avadim's 13 פרטן items contain no such lav; Nedarim's 3 do not either. (Its Chinuch 46 was already correct) |
| lo-saaseh-346 (niddah) | Ishus | **Issurei Biah** | Issurei Biah פרטן: "שלא לבעול נידה" |

**Verification:** applying exactly these 12 moves in simulation makes **all 83 hilchos counts and
all 14 sefer totals match the Hakdamah exactly** (dataset sefer totals become
75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74). No other record needs to move.

**Documentation note:** the Step 1 REPORT's sefer-level accounting attributes part of the
Kedushah −1 / Hafla'ah +1 deviation to lo-saaseh-157 — that cannot be: Shevuos → Nedarim stays
inside Sefer Hafla'ah. The Hafla'ah +1 is aseh-248 alone; the Kedushah −1 is lo-saaseh-346 alone.
Worth correcting in REPORT.md when the amendments are applied.

---

## §6 Confirmed despite a raw disagreement — concordance errata (no dataset change)

A full concordance diff produced a handful of further disagreements that resolve **in the
dataset's favor** on topic evidence; the HaMichlol Rambam-column numeral is the outlier.
Recorded here so a future re-check doesn't re-litigate them:

| Dataset pairing (CONFIRMED) | HaMichlol numeral | Why the dataset stands |
|---|---|---|
| aseh-242 ↔ Chinuch 57 (unpaid guardian) | row 57 reads "עשה יב" (12) | Topic is unambiguous (דין שומר חינם); aseh-12 is head-tefillin. Verified on the live page 2026-11-30 — the error is in HaMichlol itself |
| aseh-116 ↔ 354, aseh-117 ↔ 355 (house / field appraisals) | frozen transcription of row 355 read "קטז" | The live page reads "עשה קיז" (117) — our freeze's transcription error, not HaMichlol's (see SOURCES.md) |
| lo-186 ↔ 92 (cooking meat & milk), lo-187 ↔ 113 (eating) | both rows read "לאו קפז" (187) | Topics unambiguous; one numeral is a duplication erratum |
| lo-92 ↔ 289, lo-93 ↔ 288, lo-94 ↔ 290 (blemished offerings) | rows read צב/צד/צג (92/94/93) | Mamre's Hakdamah numbers slaughter/sprinkle/burn as 92/93/94 — "צב שלא לשחוט בעלי מומין לשם קרבן", "צג שלא לזרוק דם בעלי מומין", "צד שלא להקטיר אימורי בעלי מומין" — matching the dataset's topic pairings |
| lo-104 ↔ 366 (oil in sotah offering), lo-105 ↔ 367 (frankincense) | both rows read "לאו קד" (104) | Topics unambiguous; duplication erratum |
| aseh-231 ↔ 537 (burial) | row 537 reads "עשה רלה" (235) | 235 is the Canaanite-slave law (Chinuch 347), which the concordance also maps to 235; burial is aseh-231 by topic |
| lo-149 ↔ 449 (bikkurim) | row 449 reads "לאו קמח" (148) | Edition numbering divergence — see §3 |

---

## §7 Consolidated proposed amendments (for David's approval, item by item)

The dataset itself was not touched. If approved, apply:

- **A. Chinuch additions — 51** (§1 table): one `chinuch` assignment per record, each with its
  concordance evidence line.
- **B. Chinuch corrections — 20** (§2 table): 19 reassignments + 1 removal (lo-saaseh-148 → no
  Chinuch; §3).
- **C. Yad placement moves — 12** (§5 tables): aseh-248, lo-saaseh-303, lo-saaseh-157, aseh-23,
  aseh-181, aseh-195, aseh-114, aseh-27, aseh-90, aseh-94, lo-saaseh-262, lo-saaseh-346.

Total: **83 proposed edits.** Post-amendment state (simulation-verified): Chinuch coverage
612/613 with 487 the sole unheld siman and lo-saaseh-148 the sole unmatched record; Yad
placement counts tie to the Hakdamah at every hilchos and every sefer.

## §8 What remains genuinely open for David

1. **Nothing tasked is UNRESOLVED.** Every Step 1 revise point has a verdict with quoted evidence.
2. **Alternate-edition numbers (a schema decision, not an error):** two places where editions
   number differently — aseh-17/18 (Hakdamah order vs Warsaw) and lo-148/149 (OU/HaMichlol vs
   Warsaw/Mamre). If Kinyan Taryag will display numbers from more than one edition, the dataset
   may want an `alt_numbering` note on these four records. David's call at scoping.
3. **Representing Chinuch 487:** a Rambam-keyed dataset has no record for the Chinuch's one extra
   mitzvah. Options (stub record keyed to the Chinuch, or a note on lo-saaseh-148) belong to the
   Step 3 scoping conversation.
4. **REPORT.md erratum:** the lo-saaseh-157 sefer-accounting sentence (§5, documentation note)
   should be corrected when the amendments are applied.
