# Alternate-edition numbering — what modern publications actually print

Prepared 2026-12-11 for David's decision. Sources frozen in editions/sources/.

## The two pairs, precisely

1. **Aseh 17/18 — the two Sefer Torah mitzvos.** In the body of Sefer HaMitzvos (Warsaw 1883,
   our dataset's basis): **17 = the king** writes a Sefer Torah for himself (Devarim 17:18);
   **18 = every man** writes a Sefer Torah for himself (Devarim 31:19). In the Rambam's own
   short count at the head of Mishneh Torah (the Hakdamah list, Mechon Mamre): the order is
   reversed — **17 = every man, 18 = the king**.
2. **Lo Saaseh 148/149.** Warsaw / Hakdamah / our dataset: **148 = zar** (non-kohen) eating
   kodshei kodashim (Shemos 29:33); **149 = kohen eating bikkurim** before placement in the
   azarah (Devarim 12:17). OU Taryag and HaMichlol reverse the numerals: zar = 149,
   bikkurim = 148.

## Table — who prints what

| Source / edition | Aseh 17 | Aseh 18 | Lo 148 | Lo 149 |
|---|---|---|---|---|
| Sefer HaMitzvos, Warsaw 1883 (Sefaria Hebrew; our dataset) | king | every man | zar | bikkurim |
| Kapach, Mossad HaRav Kook (1958 Rambam La'am; 1971 with Arabic) | king* | every man* | zar* | bikkurim* |
| Bell English, Sichos in English / Chabad.org daily (from Kapach 1971) | king | every man | zar | bikkurim |
| Chavel, The Commandments, Soncino 1967 (from Kapach 1958) | king† | every man† | zar† | bikkurim† |
| Frankel edition, Bnei Brak 1992 (mainly Ibn Tibon) | king† | every man† | zar† | bikkurim† |
| Sefaria English (Nataf, 2021) | king | every man | zar | bikkurim |
| Mishneh Torah Hakdamah short count (every MT edition: Frankel, Kehot, Rambam La'am; Mamre; karvenu list) | every man | king | zar | bikkurim |
| OU Torah Taryag | king (implied) | every man | bikkurim (implied) | zar |
| HaMichlol concordance | king | every man | bikkurim | zar |
| Hebrew Wikipedia Chinuch concordance (current) | — | — | zar | — |
| Chabad 613 list (Yad order, no SM numbers) | every man listed first | king listed second | — | — |

\* Inferred: Kapach's printed volumes were not directly inspected; Bell's translation is
explicitly from Kapach's 1971 edition and cites Kapach's notes, and prints this numbering.
† Inferred from stated textual basis; printed numbering not directly inspected.
No ArtScroll Sefer HaMitzvos was found; the current Hebrew–English two-volume set sold by
Moznaim is the Bell/Sichos in English edition. Feldheim does not appear to publish its own
Sefer HaMitzvos.

## Verdict — are two numberings still published today?

**Aseh 17/18: yes, genuinely, and by design.** This is not an edition variant at all. The
Rambam himself ordered the pair one way in Sefer HaMitzvos (king first) and the other way in
the short count at the head of Mishneh Torah (every man first). Both lists are in print today
in every standard edition — anyone who opens a Frankel or Kehot Mishneh Torah sees aseh 17 =
every man in the Hakdamah list, while anyone who opens Sefer HaMitzvos in any modern edition
(Kapach, Frankel, Warsaw reprints, Bell, Sefaria) sees aseh 17 = the king. The literature
notices and discusses it: Rav Yehoshua Weitzman's Maalot shiur (2007) points out that the
Rambam kept his Sefer HaMitzvos order in the Yad short count except in two places, this being
one (the other is aseh 76/77), and builds an explanation on the reversal. So the alternate
order is neither dead nor a scribal error — it is the Rambam's own second list.

**Lo 148/149: one numbering has effectively won in the books; the other survives only in the
reference layer.** Every Sefer HaMitzvos edition and every Mishneh Torah Hakdamah list we
could check agrees: 148 = zar, 149 = bikkurim. No modern printed edition of the work itself
was found reversing them. The reversed numerals live in secondary concordances (OU Taryag,
HaMichlol) and — tellingly — in some editions of the Chabad daily-study schedule: Chabad.org
carries a standing "Note About Varying Customs" warning that in some schedule editions Day 140
has Negative Mitzvah 148 instead of 149 and Day 161 the reverse. Hebrew Wikipedia's
concordance currently gives zar = 148, i.e. the book numbering, where its HaMichlol fork
still gives 149. So the variant is real enough that a mass daily-learning program has to warn
about it, but it is not what current editions of Sefer HaMitzvos print.

**Is it noticed?** Outside people who learn by number — daily Rambam learners, concordance
users, and specialists like the Maalot shiur — effectively no. Nothing in the popular lists
flags either swap; a reader who never cross-references a number against another list will
never trip over them. The one place the lo swap surfaces for ordinary learners is the Chabad
schedule note, precisely because daily learners compare schedules.

## Recommendation (for David's decision — nothing changed)

1. **Canonical numbering: keep what the dataset already has** — the Sefer HaMitzvos body
   numbering (17 king / 18 every man; 148 zar / 149 bikkurim). It is what every modern
   edition of Sefer HaMitzvos prints, Kapach included, so it matches David's instinct to
   follow current publication.
2. **Recording the alternate is still warranted — as a note, not a second numbering system.**
   The aseh alternate is not a dead variant: it is printed in the Hakdamah of every Mishneh
   Torah, so a user cross-checking our "Aseh 17" against a Mishneh Torah will find the other
   mitzvah and think we erred. A one-line alt-numbering note on these four records (e.g.
   "in the Mishneh Torah Hakdamah list this is #18") prevents that false alarm at near-zero
   cost. For lo 148/149 the note can be smaller ("OU/HaMichlol reverse 148/149"), since only
   concordance users will meet it.
3. **Internal flag for scoping:** our dataset's aseh-17/18 records already straddle the two
   lists — the Sefer HaMitzvos description fields follow the body order (17 king), while the
   mishneh_torah_intro fields follow the Hakdamah order (17 every man). Whatever David decides
   about an alt field, the display layer must not present those two fields as if they were
   the same numbering.
