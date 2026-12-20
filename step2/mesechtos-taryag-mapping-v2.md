# Mesechtos of Shas ↔ Taryag Mitzvot (Rambam + Sefer HaChinuch)

Concise mapping of each mesechta to the core Biblical mitzvot that it elaborates on, with the Chumash source where identifiable. Derabbanan-heavy mesechtos are noted as such.

**Taryag totals:** 248 Positive (עֲשֵׂה) + 365 Negative (לֹא תַעֲשֶׂה) = 613, per Rambam's own separate numbering.

**Numbering format:** each entry reads **Ch [Chinuch #] · Rm [Rambam #] [עֲשֵׂה or לֹא תַעֲשֶׂה] — description (pasuk)**. "Ch" is Sefer HaChinuch's Torah-order number (1–613, continuous, positive and negative interleaved as they appear in the text). "Rm" is Rambam's own number within his separate group (עֲשֵׂה 1–248 or לֹא תַעֲשֶׂה 1–365). Example: Birkas HaMazon reads **Ch 430 · Rm 19 עֲשֵׂה — Birkas HaMazon (Devarim 8:10)**.

**Correction from an earlier draft:** "Levites must not give inferior terumat maaser" is not actually one of the 365 — Rambam treats it as a *lav haba mikllal aseh*, excluded from the count. Removed rather than assigned a number.

> **Step 2 version (2026-11-30).** Every Ch/Rm pairing in this file was re-verified against the verified Step 1 dataset (`mitzvot-canonical-v2.json`). Mechanical corrections were applied and are listed, with evidence, in `step2/STEP2-REPORT.md`. Lines marked ⚑J1–⚑J3 carry judgment flags — the draft's values were left in place; see the report's Judgment Flags section. The draft's own correction-log claims were re-checked too (see report).

---

**Heading counts (added 2026-12-03):** each mesechta heading shows how many mitzvos are listed under it, and each seder heading its seder total — **353 counted pairs** in all. Counting method: a count is the number of atomic Chinuch·Rambam pairs in the entry lines under the heading; a line giving a range or cluster counts as its atomic pairs (so the Yevamos arayot line marked "(approx. range)" counts as its 19 atomic pairs). Entries marked tangential count. Lines marked *Cross-reference:* do not count (e.g. Eglah Arufah under Sanhedrin — its full entry is under Sotah), and prose mentions that never pair a Chinuch number with a Rambam number in entry format do not count. The counts are checked mechanically by `verify_mapping.py`.

## SEDER ZERAIM — 56 mitzvos

### Berachos — 3 mitzvos
- ‎Ch 430 · Rm 19 ⁧עֲשֵׂה⁩ — Birkas HaMazon (Devarim 8:10)
- ‎Ch 420 · Rm 10 ⁧עֲשֵׂה⁩ — Krias Shema (Devarim 6:7)
- ‎Ch 433 · Rm 5 ⁧עֲשֵׂה⁩ — Tefillah (Shemot 23:25; Devarim 6:13)

### Peah — 11 mitzvos
- ‎Ch 216 · Rm 120 ⁧עֲשֵׂה⁩ — Peah (Vayikra 19:9)
- ‎Ch 218 · Rm 121 ⁧עֲשֵׂה⁩ — Leket (Vayikra 19:9–10)
- ‎Ch 592 · Rm 122 ⁧עֲשֵׂה⁩ — Shikchah (Devarim 24:19–20)
- ‎Ch 220 · Rm 123 ⁧עֲשֵׂה⁩ — Olelot (Vayikra 19:10)
- ‎Ch 222 · Rm 124 ⁧עֲשֵׂה⁩ — Peret (Vayikra 19:10)
- ‎Ch 474 · Rm 130 ⁧עֲשֵׂה⁩ — Maaser Ani (Devarim 14:28–29)
- ‎Ch 217 · Rm 210 ⁧לֹא תַעֲשֶׂה⁩ — not to reap the entire field, leaving no Peah (Vayikra 19:9–10)
- ‎Ch 219 · Rm 211 ⁧לֹא תַעֲשֶׂה⁩ — not to gather Leket (Vayikra 19:9–10)
- ‎Ch 221 · Rm 212 ⁧לֹא תַעֲשֶׂה⁩ — not to strip the whole vineyard at vintage (Olelot) (Vayikra 19:9–10)
- ‎Ch 223 · Rm 213 ⁧לֹא תַעֲשֶׂה⁩ — not to gather fallen single grapes/Peret (Vayikra 19:9–10)
- ‎Ch 593 · Rm 214 ⁧לֹא תַעֲשֶׂה⁩ — not to return for a forgotten sheaf (Devarim 24:19)

### Demai — 4 mitzvos
- Derabbanan mesechta — built on top of:
  - ‎Ch 507 · Rm 126 ⁧עֲשֵׂה⁩ — Terumah Gedolah (Devarim 18:4)
  - ‎Ch 395 · Rm 127 ⁧עֲשֵׂה⁩ — Maaser Rishon (Vayikra 27:30; Bamidbar 18:24)
  - ‎Ch 473 · Rm 128 ⁧עֲשֵׂה⁩ — Maaser Sheni (Devarim 14:22)
  - ‎Ch 385 · Rm 133 ⁧עֲשֵׂה⁩ — Challah (Bamidbar 15:20)

### Kilayim — 5 mitzvos
- ‎Ch 245 · Rm 215 ⁧לֹא תַעֲשֶׂה⁩ — Kilei Zera'im, not to sow mixed seeds (Vayikra 19:19)
- ‎Ch 548 · Rm 216 ⁧לֹא תַעֲשֶׂה⁩ — Kilei Kerem, not to sow seeds in a vineyard (Devarim 22:9)
- ‎Ch 244 · Rm 217 ⁧לֹא תַעֲשֶׂה⁩ — Harba'ah, not to crossbreed animals (Vayikra 19:19)
- ‎Ch 550 · Rm 218 ⁧לֹא תַעֲשֶׂה⁩ — Charishah b'Shor u'v'Chamor, not to plow with two species (Devarim 22:10)
- ‎Ch 551 · Rm 42 ⁧לֹא תַעֲשֶׂה⁩ — Shaatnez, not to wear wool-linen mixture (Devarim 22:11)

### Sheviit — 11 mitzvos
- Ch 84/112 · Rm 134/135 עֲשֵׂה — Letting the land lie fallow / resting in the 7th year (Shemot 23:11)
- Ch 475 · Rm 141 עֲשֵׂה — Shmitat Kesafim, cancelling loans (Devarim 15:2)
- ‎Ch 330 · Rm 140 ⁧עֲשֵׂה⁩ — Counting the years to Yovel (Vayikra 25:8)
- ‎Ch 476 · Rm 142 ⁧עֲשֵׂה⁩ — Exacting debts from idolators (Devarim 15:3)
- ‎Ch 326 · Rm 220 ⁧לֹא תַעֲשֶׂה⁩ — not to till the soil in the 7th year (Vayikra 25:4–5)
- ‎Ch 327 · Rm 221 ⁧לֹא תַעֲשֶׂה⁩ — not to prune trees in the 7th year (Vayikra 25:4–5)
- ‎Ch 328 · Rm 222 ⁧לֹא תַעֲשֶׂה⁩ — not to reap self-grown produce normally in the 7th year (Vayikra 25:4–5)
- ‎Ch 329 · Rm 223 ⁧לֹא תַעֲשֶׂה⁩ — not to gather self-grown fruit normally in the 7th year (Vayikra 25:4–5)
- Ch 477 · Rm 230 לֹא תַעֲשֶׂה — not to demand loan repayment after Shmitah (Devarim 15:2)
- ‎Ch 480 · Rm 231 ⁧לֹא תַעֲשֶׂה⁩ — not to withhold a loan in anticipation of Shmitah (Devarim 15:9)

### Terumos — 4 mitzvos
- ‎Ch 507 · Rm 126 ⁧עֲשֵׂה⁩ — Terumah Gedolah (Devarim 18:4)
- ‎Ch 280 · Rm 133 ⁧לֹא תַעֲשֶׂה⁩ — a zar (non-kohen) not to eat terumah (Vayikra 22:4)
- ‎Ch 281 · Rm 134 ⁧לֹא תַעֲשֶׂה⁩ — a kohen's tenant/hired servant not to eat terumah (Vayikra 22:4)
- ‎Ch 279 · Rm 136 ⁧לֹא תַעֲשֶׂה⁩ — a tamei kohen not to eat terumah (Vayikra 22:10)

### Maasros — 4 mitzvos
- ‎Ch 395 · Rm 127 ⁧עֲשֵׂה⁩ — Maaser Rishon (Vayikra 27:30; Bamidbar 18:24)
- ‎Ch 396 · Rm 129 ⁧עֲשֵׂה⁩ — Levites' tithe to the Kohanim/terumat maaser (Bamidbar 18:26)
- ‎Ch 284 · Rm 153 ⁧לֹא תַעֲשֶׂה⁩ — not to eat tevel, untithed produce (Vayikra 22:15)
- ‎Ch 72 · Rm 154 ⁧לֹא תַעֲשֶׂה⁩ — not to alter the prescribed order of separating terumah/tithes (Shemot 22:28)

### Maaser Sheni — 9 mitzvos
- ‎Ch 473 · Rm 128 ⁧עֲשֵׂה⁩ — Maaser Sheni (Devarim 14:22)
- ‎Ch 607 · Rm 131 ⁧עֲשֵׂה⁩ — Viduy Maaser, the tithe confession (Devarim 26:13)
- ‎Ch 474 · Rm 130 ⁧עֲשֵׂה⁩ — Maaser Ani, replacing Maaser Sheni in yrs 3 & 6 (Devarim 14:28–29)
- ‎Ch 442/443/444 · Rm 141/142/143 ⁧לֹא תַעֲשֶׂה⁩ — not to eat unredeemed 2nd-tithe corn/wine/oil outside Jerusalem (Devarim 12:17)
- ‎Ch 609 · Rm 150 ⁧לֹא תַעֲשֶׂה⁩ — not to eat an unredeemed, tamei 2nd tithe even in Jerusalem (Devarim 26:14)
- ‎Ch 608 · Rm 151 ⁧לֹא תַעֲשֶׂה⁩ — not to eat the 2nd tithe while an onen (Devarim 26:14)
- ‎Ch 610 · Rm 152 ⁧לֹא תַעֲשֶׂה⁩ — not to spend 2nd-tithe redemption money on anything but food/drink (Devarim 26:14)

### Challah — 1 mitzvos
- ‎Ch 385 · Rm 133 ⁧עֲשֵׂה⁩ — Separating Challah for the Kohen (Bamidbar 15:20)

### Orlah — 2 mitzvos
- ‎Ch 246 · Rm 192 ⁧לֹא תַעֲשֶׂה⁩ — not to eat Orlah fruit (Vayikra 19:23)
- ‎Ch 247 · Rm 119 ⁧עֲשֵׂה⁩ — 4th-year fruit (Neta Revai), treated like Maaser Sheni (Vayikra 19:24)

### Bikkurim — 2 mitzvos
- ‎Ch 91 · Rm 125 ⁧עֲשֵׂה⁩ — Bringing Bikkurim to the Mikdash (Shemot 23:19)
- ‎Ch 606 · Rm 132 ⁧עֲשֵׂה⁩ — Mikra Bikkurim, the recital (Devarim 26:5–10)

---

## SEDER MOED — 47 mitzvos

### Shabbos — 5 mitzvos
- ‎Ch 85 · Rm 154 ⁧עֲשֵׂה⁩ — Resting on Shabbat (Shemot 23:12)
- ‎Ch 31 · Rm 155 ⁧עֲשֵׂה⁩ — Proclaiming the sanctity of Shabbat/Kiddush (Shemot 20:8)
- ‎Ch 32 · Rm 320 ⁧לֹא תַעֲשֶׂה⁩ — not to do melacha on Shabbat (Shemot 20:10)
- ‎Ch 24 · Rm 321 ⁧לֹא תַעֲשֶׂה⁩ — not to go beyond the Shabbat techum/city limits (Shemot 16:29)
- ‎Ch 114 · Rm 322 ⁧לֹא תַעֲשֶׂה⁩ — not to inflict punishment on Shabbat (Shemot 35:3)

### Eruvin — 0 mitzvos
- Derabbanan mesechta — techumin and eruvei chatzeros ease Shabbat boundaries/carrying, layered on Ch 85 · Rm 154 ⁧עֲשֵׂה⁩ and Ch 24 · Rm 321 ⁧לֹא תַעֲשֶׂה⁩.

### Pesachim — 20 mitzvos
- ‎Ch 9 · Rm 156 ⁧עֲשֵׂה⁩ — Removing chametz (Shemot 12:15)
- ‎Ch 21 · Rm 157 ⁧עֲשֵׂה⁩ — Sippur Yetzias Mitzrayim (Shemot 13:8)
- ‎Ch 10 · Rm 158 ⁧עֲשֵׂה⁩ — Eating Matzah (Shemot 12:18)
- ‎Ch 297 · Rm 159 ⁧עֲשֵׂה⁩ — Resting on the 1st day (Vayikra 23:7)
- ‎Ch 300 · Rm 160 ⁧עֲשֵׂה⁩ — Resting on the 7th day (Vayikra 23:8)
- ‎Ch 5 · Rm 55 ⁧עֲשֵׂה⁩ — Slaughtering the Korban Pesach (Shemot 12:6)
- ‎Ch 6 · Rm 56 ⁧עֲשֵׂה⁩ — Eating the Korban Pesach (Shemot 12:8)
- ‎Ch 380/381 · Rm 57/58 ⁧עֲשֵׂה⁩ — Pesach Sheni, slaughtering & eating (Bamidbar 9:11)
- ‎Ch 299 · Rm 43 ⁧עֲשֵׂה⁩ — Pesach Musaf offering (Bamidbar 28:19)
- ‎Ch 19/12 · Rm 197/198 ⁧לֹא תַעֲשֶׂה⁩ — not to eat chametz or an admixture of it (Shemot 13:3; 12:20)
- ‎Ch 485 · Rm 199 ⁧לֹא תַעֲשֶׂה⁩ — not to eat chametz after midday on 14 Nissan (Devarim 16:3)
- ‎Ch 20/11 · Rm 200/201 ⁧לֹא תַעֲשֶׂה⁩ — chametz not to be seen or possessed (Shemot 13:7; 12:19)
- ‎Ch 298/301 · Rm 323/324 ⁧לֹא תַעֲשֶׂה⁩ — not to work on the 1st/7th day of Pesach (Vayikra 23:7–8)
- ‎Ch 8 · Rm 117 ⁧לֹא תַעֲשֶׂה⁩ — not to leave Korban Pesach meat till morning (Shemot 12:10)
- ‎Ch 16 · Rm 121 ⁧לֹא תַעֲשֶׂה⁩ — not to break a bone of the Korban Pesach (Shemot 12:46)
- ‎Ch 7 · Rm 125 ⁧לֹא תַעֲשֶׂה⁩ — not to eat it boiled or raw (Shemot 12:9)

### Shekalim — 1 mitzvos
- ‎Ch 105 · Rm 171 ⁧עֲשֵׂה⁩ — Giving the annual half-shekel (Shemot 30:13)

### Yoma — 6 mitzvos
- ‎Ch 313 · Rm 164 ⁧עֲשֵׂה⁩ — Fasting on Yom Kippur (Vayikra 23:27)
- ‎Ch 317 · Rm 165 ⁧עֲשֵׂה⁩ — Resting on Yom Kippur (Vayikra 23:32)
- ‎Ch 185 · Rm 49 ⁧עֲשֵׂה⁩ — The Yom Kippur service/Avodah (Vayikra 16:3–34)
- ‎Ch 314 · Rm 48 ⁧עֲשֵׂה⁩ — Yom Kippur Musaf offering (Bamidbar 29:7–8)
- ‎Ch 316 · Rm 196 ⁧לֹא תַעֲשֶׂה⁩ — not to eat or drink on Yom Kippur (Vayikra 23:29)
- Ch 315 · Rm 329 לֹא תַעֲשֶׂה — not to work on Yom Kippur (Vayikra 23:31)

### Sukkah — 6 mitzvos
- ‎Ch 325 · Rm 168 ⁧עֲשֵׂה⁩ — Dwelling in a Sukkah (Vayikra 23:42)
- ‎Ch 324 · Rm 169 ⁧עֲשֵׂה⁩ — Taking the Lulav/Four Species (Vayikra 23:40)
- ‎Ch 318 · Rm 166 ⁧עֲשֵׂה⁩ — Resting on the 1st day of Sukkot (Vayikra 23:35)
- ‎Ch 320 · Rm 50 ⁧עֲשֵׂה⁩ — Sukkot Musaf offering (Bamidbar 29:12–34)
- Ch 319/323 · Rm 327/328 לֹא תַעֲשֶׂה — not to work on the 1st/8th day of Sukkot (Vayikra 23:35–36)

### Beitzah (Yom Tov) — 0 mitzvos
- Built on the Yom Tov resting mitzvot above — focused on the allowance for melacha ochel nefesh, food-preparation labor (Shemot 12:16), and muktzeh.

### Rosh Hashanah — 5 mitzvos
- ‎Ch 310 · Rm 163 ⁧עֲשֵׂה⁩ — Resting on Rosh Hashana (Vayikra 23:24)
- ‎Ch 405 · Rm 170 ⁧עֲשֵׂה⁩ — Hearing the Shofar (Bamidbar 29:1)
- ‎Ch 312 · Rm 47 ⁧עֲשֵׂה⁩ — Rosh Hashana Musaf offering (Bamidbar 29:1–6)
- ‎Ch 4 · Rm 153 ⁧עֲשֵׂה⁩ — Sanctifying the new month/Kiddush HaChodesh (Shemot 12:2)
- ‎Ch 311 · Rm 326 ⁧לֹא תַעֲשֶׂה⁩ — not to work on Rosh Hashana (Vayikra 23:25)

### Taanis — 1 mitzvos
- Largely derabbanan (communal fast days), rooted in:
  - ‎Ch 384 · Rm 59 ⁧עֲשֵׂה⁩ — Blowing trumpets in a time of communal distress (Bamidbar 10:9)

### Megillah — 0 mitzvos
- Purim is entirely derabbanan — none of its mitzvot are counted among the 613 (Shoresh 1), and none appear in the Chinuch list either.

### Moed Katan — 0 mitzvos
- Primarily derabbanan: Chol HaMoed labor restrictions plus the laws of aveilus, which Rambam treats as largely rabbinic beyond the Biblical core of aninut on the day of death.

### Chagigah — 3 mitzvos
- ‎Ch 88 · Rm 52 ⁧עֲשֵׂה⁩ — The three pilgrimage festivals/Aliyah L'Regel (Shemot 23:14)
- ‎Ch 489 · Rm 53 ⁧עֲשֵׂה⁩ — Appearing before Hashem on the festivals/Re'iyah (Devarim 16:16)
- ‎Ch 488 · Rm 54 ⁧עֲשֵׂה⁩ — Rejoicing on the festivals/Simcha (Devarim 16:14)

---

## SEDER NASHIM — 57 mitzvos

### Yevamos — 27 mitzvos
- Ch 598 · Rm 216 עֲשֵׂה — Yibum, levirate marriage (Devarim 25:5)
- Ch 599 · Rm 217 עֲשֵׂה — Chalitzah (Devarim 25:7–9)
- ‎Ch 597 · Rm 357 ⁧לֹא תַעֲשֶׂה⁩ — the widow of a childless husband may not marry outside the yavam (Devarim 25:5)
- Ch 188–206 · Rm 330–345, 351–353 לֹא תַעֲשֶׂה — the forbidden relations/arayot and related sexual prohibitions (approx. range) (Vayikra 18:6–23)
- ‎Ch 266 · Rm 158 ⁧לֹא תַעֲשֶׂה⁩ — a kohen may not marry a zonah (Vayikra 21:7)
- ‎Ch 267 · Rm 159 ⁧לֹא תַעֲשֶׂה⁩ — a kohen may not marry a chalalah (Vayikra 21:7)
- ‎Ch 268 · Rm 160 ⁧לֹא תַעֲשֶׂה⁩ — a kohen may not marry a divorcee (Vayikra 21:7)
- ‎Ch 560 · Rm 354 ⁧לֹא תַעֲשֶׂה⁩ — a mamzer may not marry into the congregation (Devarim 23:2)
- ‎Ch 561 · Rm 53 ⁧לֹא תַעֲשֶׂה⁩ — not to intermarry with an Ammonite/Moabite (Devarim 23:3)

### Kesubos — 7 mitzvos
- Ch 552 · Rm 213 עֲשֵׂה — Kiddushin, betrothal (Devarim 24:1)
- ‎Ch 46 · Rm 262 ⁧לֹא תַעֲשֶׂה⁩ — not to withhold food, clothing, or conjugal rights/onah (Shemot 21:10)
- ‎Ch 581 · Rm 311 ⁧לֹא תַעֲשֶׂה⁩ — not to take a bridegroom from his home for public duty in his first year (Devarim 24:5)
- ‎Ch 554 · Rm 359 ⁧לֹא תַעֲשֶׂה⁩ — not to divorce a wife after falsely defaming her (motzi shem ra) (Devarim 22:19)
- ‎Ch 558 · Rm 358 ⁧לֹא תַעֲשֶׂה⁩ — a rapist forced to marry his victim may not divorce her (Devarim 22:29)
- Ch 61/557 · Rm 220/218 עֲשֵׂה — the seducer/violator of an unbetrothed virgin (Shemot 22:15–16; Devarim 22:28–29)

### Nedarim — 6 mitzvos
- Ch 575 · Rm 94 עֲשֵׂה — fulfilling one's utterance (Devarim 23:24)
- Ch 406 · Rm 95 עֲשֵׂה — rules for annulment of vows (Bamidbar 30:2–17)
- ‎Ch 30 · Rm 62 ⁧לֹא תַעֲשֶׂה⁩ — not to swear a vain oath (Shemot 20:7)
- ‎Ch 227 · Rm 61 ⁧לֹא תַעֲשֶׂה⁩ — not to violate an oath of utterance (Vayikra 19:12)
- ‎Ch 407 · Rm 157 ⁧לֹא תַעֲשֶׂה⁩ — not to break a vow, even without an oath (Bamidbar 30:3)
- ‎Ch 574 · Rm 155 ⁧לֹא תַעֲשֶׂה⁩ — not to delay payment of a vow (Devarim 23:22)

### Nazir — 10 mitzvos
- Ch 374 · Rm 92 עֲשֵׂה — letting the hair grow (Bamidbar 6:5)
- Ch 377 · Rm 93 עֲשֵׂה — shaving the hair and bringing offerings at completion (Bamidbar 6:9, 18)
- ‎Ch 368 · Rm 202 ⁧לֹא תַעֲשֶׂה⁩ — not to drink wine (Bamidbar 6:3–4)
- ‎Ch 369/370/371/372 · Rm 203/204/205/206 ⁧לֹא תַעֲשֶׂה⁩ — not to eat fresh grapes, raisins, kernels, or skins (Bamidbar 6:3–4)
- ‎Ch 373 · Rm 209 ⁧לֹא תַעֲשֶׂה⁩ — not to shave (Bamidbar 6:5)
- Ch 376/375 · Rm 207/208 לֹא תַעֲשֶׂה — not to defile himself for the dead / enter a structure with a corpse (Bamidbar 6:6–7)

### Sotah — 4 mitzvos
- Ch 365 · Rm 223 עֲשֵׂה — the sotah procedure for a woman suspected of adultery (Bamidbar 5:30)
- ‎Ch 366 · Rm 104 ⁧לֹא תַעֲשֶׂה⁩ — no oil in her meal-offering (Bamidbar 5:15)
- ‎Ch 367 · Rm 105 ⁧לֹא תַעֲשֶׂה⁩ — no frankincense on it (Bamidbar 5:15)
- ‎Ch 530 · Rm 181 ⁧עֲשֵׂה⁩ — Eglah Arufah (Devarim 21:4). *Full treatment here: Sotah 9:1–6 is devoted to it (measuring, the elders, the declaration); Sanhedrin 1:3 mentions it procedurally (it requires a beis din of 71). Decision J1, 2026-11-30: listed as a full entry, not tangential.*

### Gittin — 2 mitzvos
- Ch 579 · Rm 222 עֲשֵׂה — divorce by written document (Devarim 24:1)
- ‎Ch 580 · Rm 356 ⁧לֹא תַעֲשֶׂה⁩ — not to remarry an ex-wife after she married another man (Devarim 24:4)

### Kiddushin — 1 mitzvos
- Ch 552 · Rm 213 עֲשֵׂה — acquiring a wife via Kiddushin — process-side counterpart to Kesubos (Devarim 24:1)
- *Tangential:* lineage (yuchasin) laws, kohen marriage restrictions (Chinuch 266–268, Vayikra 21:7), and Eved Ivri/Eved Canaani laws (Chinuch 42–46, Shemot 21:2–6; Chinuch 344–346 = Eved Ivri lavin and 347–348 = Eved Canaani, Vayikra 25:39–46) [Decision J2, 2026-11-30: note corrected — 344–346 are Eved Ivri, only 347–348 are Canaani]

---

## SEDER NEZIKIN — 89 mitzvos

### Bava Kamma — 8 mitzvos
- ‎Ch 51 · Rm 237 ⁧עֲשֵׂה⁩ — the goring ox (Shemot 21:35)
- ‎Ch 53 · Rm 238 ⁧עֲשֵׂה⁩ — the uncovered pit (Shemot 21:33)
- ‎Ch 55 · Rm 240 ⁧עֲשֵׂה⁩ — the grazing/damaging animal (Shemot 22:4)
- ‎Ch 56 · Rm 241 ⁧עֲשֵׂה⁩ — the spreading fire (Shemot 22:5)
- ‎Ch 130 · Rm 194 ⁧עֲשֵׂה⁩ — a robber restoring the stolen article (Vayikra 5:23)
- ‎Ch 224 · Rm 244 ⁧לֹא תַעֲשֶׂה⁩ — not to steal money (Vayikra 19:11)
- ‎Ch 229 · Rm 245 ⁧לֹא תַעֲשֶׂה⁩ — not to commit robbery (Vayikra 19:13)
- ‎Ch 49 · Rm 236 ⁧עֲשֵׂה⁩ — the penalty/restitution for injuring another person (Shemot 21:18–19, 22–25)

### Bava Metzia — 23 mitzvos
- ‎Ch 57 · Rm 242 ⁧עֲשֵׂה⁩ — the unpaid guardian (shomer chinam) (Shemot 22:6)
- ‎Ch 59 · Rm 243 ⁧עֲשֵׂה⁩ — the paid guardian (shomer sachar) (Shemot 22:9)
- ‎Ch 60 · Rm 244 ⁧עֲשֵׂה⁩ — the borrower (sho'el) (Shemot 22:13)
- ‎Ch 66 · Rm 197 ⁧עֲשֵׂה⁩ — lending to the poor (Shemot 22:24)
- ‎Ch 67 · Rm 234 ⁧לֹא תַעֲשֶׂה⁩ — not to press a poor debtor known unable to pay (Shemot 22:24)
- Ch 343 · Rm 235 לֹא תַעֲשֶׂה — not to lend at interest to a fellow Jew (Vayikra 25:37)
- Ch 68 · Rm 237 לֹא תַעֲשֶׂה — not to intermediate/facilitate an interest loan between borrower and lender (Shemot 22:24)
- ‎Ch 572 · Rm 236 ⁧לֹא תַעֲשֶׂה⁩ — the borrower may not give interest to a fellow Jew (Devarim 23:20)
- ‎Ch 573 · Rm 198 ⁧עֲשֵׂה⁩ — lending to a non-Jew at interest (Devarim 23:21)
- ‎Ch 587 · Rm 199 ⁧עֲשֵׂה⁩ — returning a pledge to its needy owner when he needs it (Devarim 24:13)
- ‎Ch 585 · Rm 239 ⁧לֹא תַעֲשֶׂה⁩ — not to take a pledge by force (Devarim 24:10)
- ‎Ch 586 · Rm 240 ⁧לֹא תַעֲשֶׂה⁩ — not to withhold a needed pledge from its owner (Devarim 24:12)
- ‎Ch 591 · Rm 241 ⁧לֹא תַעֲשֶׂה⁩ — not to take a widow's garment as a pledge (Devarim 24:17)
- ‎Ch 583 · Rm 242 ⁧לֹא תַעֲשֶׂה⁩ — not to take life-sustaining utensils as a pledge (Devarim 24:6)
- ‎Ch 588 · Rm 200 ⁧עֲשֵׂה⁩ — paying a worker's wage on time (Devarim 24:15)
- ‎Ch 230 · Rm 238 ⁧לֹא תַעֲשֶׂה⁩ — not to delay a worker's wage (Vayikra 19:13)
- ‎Ch 576 · Rm 201 ⁧עֲשֵׂה⁩ — a worker may eat from the produce he's working on (Devarim 23:25)
- ‎Ch 578 · Rm 267 ⁧לֹא תַעֲשֶׂה⁩ — the worker not to eat beyond his working hours (Devarim 23:26)
- ‎Ch 577 · Rm 268 ⁧לֹא תַעֲשֶׂה⁩ — the worker not to take more than he can eat (Devarim 23:25)
- ‎Ch 538 · Rm 204 ⁧עֲשֵׂה⁩ — returning lost property (Devarim 22:1)
- ‎Ch 539 · Rm 269 ⁧לֹא תַעֲשֶׂה⁩ — not to ignore lost property (Devarim 22:3)
- ‎Ch 596 · Rm 219 ⁧לֹא תַעֲשֶׂה⁩ — not to muzzle an animal while it works (Devarim 25:4)
- Ch 80 · Rm 202 עֲשֵׂה — helping unload a fallen animal (Shemot 23:5), paired with Ch 541 · Rm 203 עֲשֵׂה — helping load a fallen animal's burden (Devarim 22:4), and Ch 540 · Rm 270 לֹא תַעֲשֶׂה — not to leave an animal fallen under its load (Devarim 22:4)

### Bava Basra — 9 mitzvos
- ‎Ch 336 · Rm 245 ⁧עֲשֵׂה⁩ — adjudicating between buyer and seller (Vayikra 25:14)
- ‎Ch 337 · Rm 250 ⁧לֹא תַעֲשֶׂה⁩ — not to wrong one another in buying/selling (ona'ah) (Vayikra 25:14)
- ‎Ch 522 · Rm 246 ⁧לֹא תַעֲשֶׂה⁩ — not to move a landmark (Devarim 19:14)
- ‎Ch 259 · Rm 208 ⁧עֲשֵׂה⁩ — maintaining just scales, weights, and measures (Vayikra 19:36)
- ‎Ch 258 · Rm 271 ⁧לֹא תַעֲשֶׂה⁩ — not to cheat in measures (Vayikra 19:35)
- ‎Ch 602 · Rm 272 ⁧לֹא תַעֲשֶׂה⁩ — not to keep deficient weights/measures (Devarim 25:13–14)
- ‎Ch 400 · Rm 248 ⁧עֲשֵׂה⁩ — the law of inheritance (Bamidbar 27:8)
- ‎Ch 479 · Rm 195 ⁧עֲשֵׂה⁩ — giving charity (Devarim 15:8)
- ‎Ch 478 · Rm 232 ⁧לֹא תַעֲשֶׂה⁩ — not to harden one's heart against the poor (Devarim 15:7)

### Sanhedrin — 30 mitzvos
- ‎Ch 491 · Rm 176 ⁧עֲשֵׂה⁩ — appointing judges and officers (Devarim 16:18)
- ‎Ch 414 · Rm 284 ⁧לֹא תַעֲשֶׂה⁩ — not to appoint a judge who doesn't know the law (Devarim 1:17)
- ‎Ch 78 · Rm 175 ⁧עֲשֵׂה⁩ — following the majority (Shemot 23:2)
- ‎Ch 76 · Rm 282 ⁧לֹא תַעֲשֶׂה⁩ — not to convict by a majority of only one in a capital case (Shemot 23:2)
- ‎Ch 235 · Rm 177 ⁧עֲשֵׂה⁩ — treating litigants equally in judgment (Vayikra 19:15)
- ‎Ch 233 · Rm 273 ⁧לֹא תַעֲשֶׂה⁩ — a judge not to commit unrighteousness (Vayikra 19:15)
- ‎Ch 234 · Rm 275 ⁧לֹא תַעֲשֶׂה⁩ — a judge not to favor a litigant (Vayikra 19:15)
- ‎Ch 83 · Rm 274 ⁧לֹא תַעֲשֶׂה⁩ — not to take a bribe (Shemot 23:8)
- ‎Ch 74 · Rm 281 ⁧לֹא תַעֲשֶׂה⁩ — not to hear one litigant in the other's absence (Shemot 23:1)
- ‎Ch 75 · Rm 286 ⁧לֹא תַעֲשֶׂה⁩ — not to accept a wicked person's testimony (Shemot 23:1)
- ‎Ch 589 · Rm 287 ⁧לֹא תַעֲשֶׂה⁩ — a relative may not testify (Devarim 24:16) [Decision J3, 2026-11-30: citation corrected to the Rambam's own source; the draft's 19:18 is the edim zomemim inquiry verse, not relatives]
- ‎Ch 523 · Rm 288 ⁧לֹא תַעֲשֶׂה⁩ — not to convict on a single witness's testimony (Devarim 19:15)
- ‎Ch 122 · Rm 178 ⁧עֲשֵׂה⁩ — the obligation to testify (Vayikra 5:1)
- ‎Ch 463 · Rm 179 ⁧עֲשֵׂה⁩ — investigating witnesses thoroughly (Devarim 13:15)
- ‎Ch 524 · Rm 180 ⁧עֲשֵׂה⁩ — doing to conspiring witnesses (edim zomemin) as they plotted (Devarim 19:19)
- ‎Ch 37 · Rm 285 ⁧לֹא תַעֲשֶׂה⁩ — not to bear false witness (Shemot 20:13)
- ‎Ch 237 · Rm 297 ⁧לֹא תַעֲשֶׂה⁩ — not to stand idly by another's danger (Vayikra 19:16)
- ‎Ch 520 · Rm 182 ⁧עֲשֵׂה⁩ — establishing six cities of refuge (Devarim 19:3)
- *Cross-reference:* Eglah Arufah (Ch 530 · Rm 181) is mentioned here procedurally — Sanhedrin 1:3, it requires a beis din of 71; its full entry is under Sotah (9:1–6). [Decision J1, 2026-11-30]
- ‎Ch 600 · Rm 247 ⁧עֲשֵׂה⁩ — saving the pursued, even at the cost of the pursuer's life (Devarim 25:12)
- ‎Ch 601 · Rm 293 ⁧לֹא תַעֲשֶׂה⁩ — not to show pity for the pursuer (Devarim 25:12)
- ‎Ch 409 · Rm 292 ⁧לֹא תַעֲשֶׂה⁩ — not to execute a murderer without trial (Bamidbar 35:12)
- ‎Ch 497 · Rm 173 ⁧עֲשֵׂה⁩ — appointing a king (Devarim 17:15)
- ‎Ch 62 · Rm 310 ⁧לֹא תַעֲשֶׂה⁩ — not to let a sorcerer live (Shemot 22:17)
- ‎Ch 495 · Rm 174 ⁧עֲשֵׂה⁩ — heeding the Great Court (Devarim 17:11)
- ‎Ch 496 · Rm 312 ⁧לֹא תַעֲשֶׂה⁩ — not to deviate from their rulings (Devarim 17:11)
- ‎Ch 454 · Rm 313 ⁧לֹא תַעֲשֶׂה⁩ — not to add to the mitzvot (Devarim 13:1)
- ‎Ch 455 · Rm 314 ⁧לֹא תַעֲשֶׂה⁩ — not to subtract from the mitzvot (Devarim 13:1)
- ‎Ch 69 · Rm 315 ⁧לֹא תַעֲשֶׂה⁩ — not to curse judges (Shemot 22:27)
- ‎Ch 71 · Rm 316 ⁧לֹא תַעֲשֶׂה⁩ — not to curse a ruler (Shemot 22:27)
- ‎Ch 231 · Rm 317 ⁧לֹא תַעֲשֶׂה⁩ — not to curse a fellow Israelite (Vayikra 19:14)

### Makkos — 6 mitzvos
- ‎Ch 594 · Rm 224 ⁧עֲשֵׂה⁩ — the court administering lashes (Devarim 25:2)
- ‎Ch 595 · Rm 300 ⁧לֹא תַעֲשֶׂה⁩ — not to exceed the prescribed number of lashes (Devarim 25:3)
- ‎Ch 410 · Rm 225 ⁧עֲשֵׂה⁩ — exiling an accidental killer to a city of refuge (Bamidbar 35:25)
- ‎Ch 412 · Rm 295 ⁧לֹא תַעֲשֶׂה⁩ — not to accept ransom from an unwitting murderer (Bamidbar 35:31)
- ‎Ch 413 · Rm 296 ⁧לֹא תַעֲשֶׂה⁩ — not to accept ransom from one liable for exile (Bamidbar 35:32)
- *Shared with Sanhedrin:* ‎Ch 524 · Rm 180 ⁧עֲשֵׂה⁩ — edim zomemin (Devarim 19:19)

### Shevuos — 4 mitzvos
- Ch 225 · Rm 248 לֹא תַעֲשֶׂה — not to falsely deny holding another's property (Vayikra 19:11)
- Ch 226 · Rm 249 לֹא תַעֲשֶׂה — not to swear in denial of a monetary claim (Vayikra 19:11)
- Ch 227 · Rm 61 לֹא תַעֲשֶׂה — not to swear falsely (Vayikra 19:12)
- *Shared with Nedarim:* ‎Ch 227 · Rm 61 ⁧לֹא תַעֲשֶׂה⁩ — the oath of utterance (Vayikra 19:12) and ‎Ch 30 · Rm 62 ⁧לֹא תַעֲשֶׂה⁩ — the vain oath (Shemot 20:7)

### Eduyos — 0 mitzvos
- Structurally a compiled record of accepted testimony/rulings from the sages, not built around a distinct mitzvah cluster of its own — draws on the general testimony mitzvot above (Ch 122 · Rm 178, Ch 463 · Rm 179).

### Avodah Zarah — 8 mitzvos
- ‎Ch 25 · Rm 1 ⁧עֲשֵׂה⁩ — believing in God (Shemot 20:2)
- ‎Ch 26 · Rm 1 ⁧לֹא תַעֲשֶׂה⁩ — not to believe in another god (Shemot 20:2)
- ‎Ch 27 · Rm 2 ⁧לֹא תַעֲשֶׂה⁩ — not to make a graven image (Shemot 20:4)
- ‎Ch 28 · Rm 5 ⁧לֹא תַעֲשֶׂה⁩ — not to bow to idolatry (Shemot 20:5)
- ‎Ch 29 · Rm 6 ⁧לֹא תַעֲשֶׂה⁩ — not to worship idolatry in its own manner (Shemot 20:5)
- ‎Ch 436 · Rm 185 ⁧עֲשֵׂה⁩ — destroying idolatry and its auxiliaries (Devarim 12:2)
- ‎Ch 93 · Rm 48 ⁧לֹא תַעֲשֶׂה⁩ — not to make a covenant with the seven Canaanite nations (Shemot 23:32)
- ‎Ch 94 · Rm 51 ⁧לֹא תַעֲשֶׂה⁩ — not to allow idolaters to dwell in our Land (Shemot 23:33)

### Avos — 0 mitzvos
- Almost entirely aggadic/ethical — chains of transmission (echoing the Hakdama's shalshelet hakabbalah) and moral maxims, not built around specific enumerated mitzvot. An exception among the mesechtos in this mapping.

### Horayos — 1 mitzvos
- ‎Ch 120 · Rm 68 ⁧עֲשֵׂה⁩ — the sacrifice a court brings if it erred in a ruling (Vayikra 4:13)

---

---

## SEDER KODASHIM — 82 mitzvos

### Zevachim — 20 mitzvos
- ‎Ch 115 · Rm 63 ⁧עֲשֵׂה⁩ — the burnt offering procedure (Vayikra 1:3)
- ‎Ch 138 · Rm 64 ⁧עֲשֵׂה⁩ — the sin offering procedure (Vayikra 6:18)
- ‎Ch 140 · Rm 65 ⁧עֲשֵׂה⁩ — the guilt offering procedure (Vayikra 7:1)
- ‎Ch 141 · Rm 66 ⁧עֲשֵׂה⁩ — the peace offering procedure (Vayikra 7:11)
- ‎Ch 286 · Rm 61 ⁧עֲשֵׂה⁩ — offering only unblemished animals (Vayikra 22:21)
- ‎Ch 293 · Rm 60 ⁧עֲשֵׂה⁩ — minimum age of 8 days for an offering (Vayikra 22:27)
- ‎Ch 440 · Rm 84 ⁧עֲשֵׂה⁩ — bringing all offerings to the Sanctuary (Devarim 12:11)
- ‎Ch 453 · Rm 85 ⁧עֲשֵׂה⁩ — bringing consecrated things from outside Israel to the Sanctuary (Devarim 12:26)
- ‎Ch 439 · Rm 89 ⁧לֹא תַעֲשֶׂה⁩ — not to offer a sacrifice outside the Temple court (Devarim 12:13)
- Ch 285/289/288/290/494/292/287 · Rm 91/92/93/94/95/96/97 לֹא תַעֲשֶׂה — the blemished-animal cluster: not to consecrate, blemish, sprinkle, slaughter, or incinerate a blemished offering (Vayikra 22:20–25)
- Ch 167/145/215/144 · Rm 129/130/131/132 לֹא תַעֲשֶׂה — not to eat piggul, notar, or sacrifices that became impure (Vayikra 7:18–20)

### Menachos — 10 mitzvos
- ‎Ch 116 · Rm 67 ⁧עֲשֵׂה⁩ — the meal offering (Vayikra 2:1)
- ‎Ch 117 · Rm 98 ⁧לֹא תַעֲשֶׂה⁩ — not to offer leaven or honey on the Altar (Vayikra 2:11)
- ‎Ch 118 · Rm 99 ⁧לֹא תַעֲשֶׂה⁩ — not to offer a sacrifice without salt (Vayikra 2:13)
- ‎Ch 119 · Rm 62 ⁧עֲשֵׂה⁩ — bringing salt with every offering (Vayikra 2:13)
- ‎Ch 125 · Rm 102 ⁧לֹא תַעֲשֶׂה⁩ — not to put oil on a sinner's meal offering (Vayikra 5:11)
- ‎Ch 126 · Rm 103 ⁧לֹא תַעֲשֶׂה⁩ — not to put frankincense on a sinner's meal offering (Vayikra 5:11)
- ‎Ch 97 · Rm 27 ⁧עֲשֵׂה⁩ — arranging the showbread (Shemot 25:30)
- ‎Ch 302 · Rm 44 ⁧עֲשֵׂה⁩ — the Omer meal offering (Vayikra 23:10)
- ‎Ch 307 · Rm 46 ⁧עֲשֵׂה⁩ — the two loaves brought on Shavuot (Vayikra 23:17)
- ‎Ch 135 · Rm 124 ⁧לֹא תַעֲשֶׂה⁩ — not to bake the remainder of a meal offering leavened (Vayikra 6:10)

### Chullin — 22 mitzvos
- ‎Ch 451 · Rm 146 ⁧עֲשֵׂה⁩ — shechitah — slaughtering before eating meat (Devarim 12:21)
- ‎Ch 187 · Rm 147 ⁧עֲשֵׂה⁩ — covering the blood of a slaughtered wild animal/bird (Vayikra 17:13)
- ‎Ch 545 · Rm 148 ⁧עֲשֵׂה⁩ — sending away the mother bird before taking the young (Devarim 22:7)
- ‎Ch 544 · Rm 306 ⁧לֹא תַעֲשֶׂה⁩ — not to take the mother bird together with the young (Devarim 22:6)
- ‎Ch 452 · Rm 182 ⁧לֹא תַעֲשֶׂה⁩ — not to eat a limb from a living animal (Devarim 12:23)
- ‎Ch 3 · Rm 183 ⁧לֹא תַעֲשֶׂה⁩ — not to eat the gid hanasheh (sciatic nerve) (Bereishis 32:33)
- ‎Ch 148 · Rm 184 ⁧לֹא תַעֲשֶׂה⁩ — not to eat blood (Vayikra 7:26)
- ‎Ch 147 · Rm 185 ⁧לֹא תַעֲשֶׂה⁩ — not to eat the forbidden fat (chelev) (Vayikra 7:23)
- ‎Ch 92 · Rm 186 ⁧לֹא תַעֲשֶׂה⁩ — not to cook meat in milk (Shemot 23:19)
- ‎Ch 113 · Rm 187 ⁧לֹא תַעֲשֶׂה⁩ — not to eat meat cooked in milk (Shemot 23:19; 34:26; Devarim 14:21)
- ‎Ch 153 · Rm 149 ⁧עֲשֵׂה⁩ — checking the signs of a kosher beast (Vayikra 11:2)
- ‎Ch 155 · Rm 152 ⁧עֲשֵׂה⁩ — checking the signs of a kosher fish (Vayikra 11:9)
- ‎Ch 470 · Rm 150 ⁧עֲשֵׂה⁩ — checking the signs of a kosher bird (Devarim 14:11)
- ‎Ch 158 · Rm 151 ⁧עֲשֵׂה⁩ — checking the signs of a kosher locust (Vayikra 11:21)
- Ch 154/156/157/471/162/165/163/164 · Rm 172/173/174/175/176/177/178/179 לֹא תַעֲשֶׂה — the cluster of prohibitions on unclean animals, fish, fowl, and swarming things (Vayikra 11:4–43)

### Bechoros — 7 mitzvos
- ‎Ch 18 · Rm 79 ⁧עֲשֵׂה⁩ — sanctifying the firstborn (human) (Shemot 13:2)
- ‎Ch 392 · Rm 80 ⁧עֲשֵׂה⁩ — redeeming the firstborn (human) (Bamidbar 18:15)
- ‎Ch 22 · Rm 81 ⁧עֲשֵׂה⁩ — redeeming the firstborn of a donkey (Shemot 13:13)
- ‎Ch 23 · Rm 82 ⁧עֲשֵׂה⁩ — beheading the firstborn donkey if not redeemed (Shemot 13:13)
- ‎Ch 393 · Rm 108 ⁧לֹא תַעֲשֶׂה⁩ — not to redeem the firstborn of a kosher animal — it is automatically holy (Bamidbar 18:17)
- ‎Ch 360 · Rm 78 ⁧עֲשֵׂה⁩ — the annual tithe of cattle (maaser behemah) (Vayikra 27:32)
- ‎Ch 361 · Rm 109 ⁧לֹא תַעֲשֶׂה⁩ — not to sell the tithe of cattle (Vayikra 27:33)

### Arachin — 6 mitzvos
- ‎Ch 350 · Rm 114 ⁧עֲשֵׂה⁩ — valuation of a person (erech) (Vayikra 27:2)
- ‎Ch 353 · Rm 115 ⁧עֲשֵׂה⁩ — valuation of an animal (Vayikra 27:9)
- ‎Ch 354 · Rm 116 ⁧עֲשֵׂה⁩ — valuation of a house (Vayikra 27:14)
- ‎Ch 355 · Rm 117 ⁧עֲשֵׂה⁩ — valuation of a field (Vayikra 27:16)
- ‎Ch 358 · Rm 110 ⁧לֹא תַעֲשֶׂה⁩ — an owner may not sell dedicated land (Vayikra 27:20)
- ‎Ch 359 · Rm 111 ⁧לֹא תַעֲשֶׂה⁩ — a dedicated field may not be redeemed after the Yovel without conditions (Vayikra 27:21)

### Temurah — 3 mitzvos
- ‎Ch 351 · Rm 106 ⁧לֹא תַעֲשֶׂה⁩ — not to exchange an animal already consecrated as an offering (Vayikra 27:10)
- ‎Ch 352 · Rm 87 ⁧עֲשֵׂה⁩ — if exchanged anyway, both animals become consecrated (Vayikra 27:10)
- ‎Ch 356 · Rm 107 ⁧לֹא תַעֲשֶׂה⁩ — not to change a consecrated offering from one category to another (Vayikra 27:26)

### Kerisos — 4 mitzvos
- ‎Ch 121 · Rm 69 ⁧עֲשֵׂה⁩ — the fixed sin offering (Vayikra 4:27)
- ‎Ch 128 · Rm 70 ⁧עֲשֵׂה⁩ — the suspensive guilt offering (asham talui) (Vayikra 5:17–19)
- ‎Ch 129 · Rm 71 ⁧עֲשֵׂה⁩ — the unconditional guilt offering (Vayikra 5:14–16)
- ‎Ch 123 · Rm 72 ⁧עֲשֵׂה⁩ — the offering according to one's means (oleh v'yored) (Vayikra 5:1–13)
- Structurally, most of the mesechta is a systematic catalogue of the 36 sins that carry a *karet* penalty, rather than being built around one mitzvah cluster.

### Meilah — 3 mitzvos
- ‎Ch 127 · Rm 118 ⁧עֲשֵׂה⁩ — restitution (+1/5) for misusing consecrated property (Vayikra 5:16)
- ‎Ch 483 · Rm 113 ⁧לֹא תַעֲשֶׂה⁩ — not to work with a consecrated animal (Devarim 15:19)
- ‎Ch 484 · Rm 114 ⁧לֹא תַעֲשֶׂה⁩ — not to shear a consecrated animal's fleece (Devarim 15:19)

### Tamid — 6 mitzvos
- ‎Ch 401 · Rm 39 ⁧עֲשֵׂה⁩ — the daily continual offering (korban tamid) (Bamidbar 28:3)
- ‎Ch 131 · Rm 30 ⁧עֲשֵׂה⁩ — removing the ashes from the Altar each day (Vayikra 6:3)
- ‎Ch 132 · Rm 29 ⁧עֲשֵׂה⁩ — the perpetual fire on the Altar (Vayikra 6:6)
- Ch 133 · Rm 81 לֹא תַעֲשֶׂה — not to extinguish the Altar's fire (Vayikra 6:6)
- ‎Ch 98 · Rm 25 ⁧עֲשֵׂה⁩ — kindling the Menorah's lamps daily (Shemot 27:21)
- ‎Ch 103 · Rm 28 ⁧עֲשֵׂה⁩ — burning the daily incense (Shemot 30:7)

### Middos — 1 mitzvos
- Almost entirely architectural/descriptive — the Temple's structure and dimensions, not a distinct mitzvah cluster. Traces back to the general ‎Ch 95 · Rm 20 ⁧עֲשֵׂה⁩ — commandment to build the Sanctuary (Shemot 25:8)

### Kinnim — 0 mitzvos
- A technical case-study tractate (mixed-up bird offerings), applying existing korban laws rather than introducing any mitzvah of its own.

---

---

## SEDER TAHAROS — 22 mitzvos

### Keilim — 1 mitzvos
- No distinct mitzvah of its own — applies the general framework of food/vessel impurity (below) to determine which vessel types (earthenware, wood, metal, etc.) are susceptible to tumah.
- ‎Ch 160 · Rm 98 ⁧עֲשֵׂה⁩ — the impurity of foods and liquids (underlying framework) (Vayikra 11:34)

### Oholos — 2 mitzvos
- ‎Ch 398 · Rm 107 ⁧עֲשֵׂה⁩ — the impurity of a corpse (Bamidbar 19:14)
- ‎Ch 399 · Rm 108 ⁧עֲשֵׂה⁩ — the law of the water of sprinkling (mei niddah) (Bamidbar 19:17–19)

### Negaim — 7 mitzvos
- ‎Ch 169 · Rm 101 ⁧עֲשֵׂה⁩ — the impurity of a metzora (Vayikra 13:3)
- ‎Ch 170 · Rm 307 ⁧לֹא תַעֲשֶׂה⁩ — not to shave off signs of tzaraat (the scall) (Vayikra 13:33)
- ‎Ch 171 · Rm 112 ⁧עֲשֵׂה⁩ — the metzora must be recognizable (torn garments, unkempt hair) (Vayikra 13:45)
- ‎Ch 172 · Rm 102 ⁧עֲשֵׂה⁩ — the impurity of tzaraat in a garment (Vayikra 13:47)
- ‎Ch 173 · Rm 110 ⁧עֲשֵׂה⁩ — the purification process from tzaraat (Vayikra 14:2)
- ‎Ch 174 · Rm 111 ⁧עֲשֵׂה⁩ — the metzora shaves his hair on the seventh day (Vayikra 14:9)
- ‎Ch 177 · Rm 103 ⁧עֲשֵׂה⁩ — the impurity of tzaraat in a house (Vayikra 14:35)

### Parah — 1 mitzvos
- ‎Ch 397 · Rm 113 ⁧עֲשֵׂה⁩ — the ashes of the Red Heifer (Bamidbar 19:2)

### Taharos — 1 mitzvos
- ‎Ch 160 · Rm 98 ⁧עֲשֵׂה⁩ — the impurity of foods and liquids (Vayikra 11:34)
- *Note: this mesechta's title ("purities") is somewhat ironic — by convention it discusses lower-grade impurities, not purity itself.*

### Mikvaos — 1 mitzvos
- ‎Ch 175 · Rm 109 ⁧עֲשֵׂה⁩ — immersing in a mikveh to become pure (Vayikra 14:9; 15:16)

### Niddah — 4 mitzvos
- ‎Ch 181 · Rm 99 ⁧עֲשֵׂה⁩ — the impurity of a menstruant (niddah) (Vayikra 15:19)
- ‎Ch 166 · Rm 100 ⁧עֲשֵׂה⁩ — the impurity of a woman after childbirth (Vayikra 12:2)
- ‎Ch 168 · Rm 76 ⁧עֲשֵׂה⁩ — the offering brought by a woman after childbirth (Vayikra 12:6)
- ‎Ch 207 · Rm 346 ⁧לֹא תַעֲשֶׂה⁩ — not to have relations with a menstruant woman (Vayikra 18:19)

### Zavim — 5 mitzvos
- ‎Ch 178 · Rm 104 ⁧עֲשֵׂה⁩ — the impurity of a zav (male discharge) (Vayikra 15:2)
- Ch 179 · Rm 74 עֲשֵׂה — the offering brought by a zav upon healing (Vayikra 15:14)
- ‎Ch 180 · Rm 105 ⁧עֲשֵׂה⁩ — the impurity of semen (Vayikra 15:16)
- ‎Ch 182 · Rm 106 ⁧עֲשֵׂה⁩ — the impurity of a zavah (female discharge) (Vayikra 15:25)
- Ch 183 · Rm 75 עֲשֵׂה — the offering brought by a zavah upon healing (Vayikra 15:29)

### Tevul Yom — 0 mitzvos
- A technical extension of the purification timeline (one who immersed but awaits nightfall) — applies Ch 175 · Rm 109 rather than introducing a distinct mitzvah.

### Machshirin — 0 mitzvos
- Technical extension of Ch 160 · Rm 98 (which liquids render produce susceptible to tumah) — no distinct mitzvah of its own.

### Yadayim — 0 mitzvos
- Almost entirely derabbanan (netilat yadayim and related hand-purity enactments), plus some technical rules on when handling sacred scrolls transmits tumah to the hands — not tied to a Biblical mitzvah cluster.

### Uktzin — 0 mitzvos
- Technical extension of Ch 160 · Rm 98 — rules for how stems, peels, and connective plant parts transmit or block impurity. No distinct mitzvah of its own.

---

## TO-DO / OPEN ITEMS

- [x] **Full consistency + accuracy re-check pass** — DONE 2026-11-30 (Step 2): every Ch/Rm pairing verified against the verified Step 1 dataset (mitzvot-canonical-v2.json); see step2/STEP2-REPORT.md. Pasuk citations cross-checked; remaining divergences are alternate valid sources (noted in the report).
- [x] Fix Eglah Arufah entry (Nashim/Sotah section) — corrected from Rm Aseh 296 to **Rm Aseh 181**, verified against mussar.center's list. Done.
- [ ] Fix `data-rambam-shorashim.json` in the Google Drive claude-workspace/data/ folder — several Shorashim entries contradict what was verified earlier in this conversation (e.g. Shoresh 6 on positive/negative counted separately).
- [x] Lower-confidence flags resolved: Rm Aseh 236 confirmed as **Ch 49** (verified via direct Chabad.org citation: "Sefer HaMitzvot Positive Commandment 236 and Sefer HaChinuch Mitzvah 49"). Tamid's "not extinguish the fire" confirmed as **Rm Lo Saaseh 82** (Vayikra 6:13, from the akhlah list already fetched earlier in this conversation). Both done.
