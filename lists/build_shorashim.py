#!/usr/bin/env python3
"""Build shorashim-guide.md. Hebrew titles and quote snippets are taken from /
checked against the frozen Shorashim source; explanations are faithful summaries."""
import json, re
from pathlib import Path

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
SHO = json.loads((ROOT / "step1/sources/sefer-hamitzvot-shorashim.json").read_text())
def clean(s): return re.sub(r"<[^>]+>", "", s or "").strip()
HE = [v for v in SHO["versions"] if v["language"] == "he"][0]["text"]
TITLES = [clean(sec[0]).rstrip(":").rstrip(".") for sec in HE]

# (plain-English explanation, Rambam's own example(s), verbatim Hebrew snippet from the shoresh)
CONTENT = [
 ("Only mitzvos of the Torah itself belong in the 613. A law instituted by the Sages — however binding — was not \"stated to Moshe at Sinai\" (Makkos 23b), so it is not counted.",
  "Others erred and counted the Chanukah light and the reading of the Megillah among the positive commandments — and likewise the hundred daily blessings, visiting the sick, burying the dead and completing Hallel on eighteen days. All of these are rabbinic, so none is counted.",
  "ומנו נר חנוכה ומקרא מגילה מכלל מצות עשה"),
 ("A law that reaches us only through the Sages' exposition — one of the thirteen hermeneutic principles, or a textual inclusion (ribui) — is not counted as a separate mitzvah, unless the Sages themselves state that it is a Torah law received from Moshe. What is derived from the 613 root mitzvos is a branch, not another root.",
  "From \"והודעת להם את הדרך ילכו בה\" (Exodus 18:20) the Sages derived acts of kindness, visiting the sick, burial of the dead, the laws, and going beyond the letter of the law. Some counted each of these as its own mitzvah; in fact they all fall under the one written command, \"ואהבת לרעך כמוך\" — you shall love your neighbor as yourself.",
  "את הדרך זו גמילות חסדים"),
 ("The 613 are the mitzvos that bind all generations — an \"inheritance of the congregation of Yaakov\" (Deuteronomy 33:4). A command given for one time or one situation only, even if given at Sinai, is not counted.",
  "The Rambam lists commands others wrongly counted: \"make a seraph and mount it on a standard\" (Numbers 21:8), putting a jar of manna aside (Exodus 16:33), not leaving manna over until morning (Exodus 16:19), and the instructions concerning Moav and Ammon (Deuteronomy 2:9, 19). All were temporary, so none is counted.",
  "עשה לך שרף ושים אותו על נס"),
 ("A verse that commands observance of the Torah as a whole — \"keep all that I have told you\" — is not a separate mitzvah, because it commands no specific act and prohibits no specific act.",
  "\"קדושים תהיו\" — \"You shall be holy\" (Leviticus 19:2) — was counted by others as a positive commandment. The Rambam explains it is a command to keep the whole Torah: be holy by doing all that was commanded and avoiding all that was prohibited.",
  "שמנו קדושים תהיו מצוה מכלל מצות עשה"),
 ("When the Torah states the reason for a mitzvah in language that sounds like a prohibition, the reason is not itself another mitzvah. Only the act commanded or prohibited is counted.",
  "After forbidding a man to remarry his divorced wife, the Torah says \"ולא תחטיא את הארץ\" — \"you must not bring sin upon the land\" (Deuteronomy 24:4). That clause is the reason for the prohibition, not a second prohibition. So too \"lest the land fall into harlotry\" (Leviticus 19:29).",
  "ולא תחטיא את הארץ"),
 ("This is the one principle that adds rather than excludes: when a single mitzvah contains both a positive and a negative element, each is counted in its own list — the aseh among the positive commandments and the lav among the negative ones.",
  "Shabbos, the festivals and shemittah: resting is a positive commandment and working is a negative one. Yom Kippur: fasting is the aseh, eating the lav. Sending away the mother bird (Deuteronomy 22:6–7): \"do not take the mother with the young\" is the lav, \"you shall surely send away the mother\" the aseh.",
  "כמו שבת ויום טוב ושמטה"),
 ("The fine details and case-laws that flow out of a mitzvah (dikdukei hamitzvah) are part of that mitzvah, not new mitzvos. A mitzvah is a received legal construct; its applications are its laws, not its count.",
  "Yibum (levirate marriage) and chalitzah are two positive commandments — about that there is no argument. But their case distinctions (which women must do chalitzah, which yibum, which either, which neither) would alone add more than a hundred \"mitzvos\" from Tractate Yevamos if every detail were counted separately.",
  "המשל בזה החליצה והיבום הם שתי מצות עשה"),
 ("A statement that negates an obligation (shelilah) is not a prohibition (azharah), even though Hebrew uses the same word \"לא\" for both. A prohibition commands that something not be done; a negation merely informs us that a law does not apply.",
  "Of the Hebrew maidservant the Torah says \"לא תצא כצאת העבדים\" — \"she does not go out like the release of [Canaanite] slaves\" (Exodus 21:7). Another counter counted this as a negative commandment; the Rambam explains it only negates a law — she does not go free for the loss of a limb as a Canaanite slave does — and prohibits nothing.",
  "לא תצא כצאת העבדים"),
 ("What is counted is the deed, belief, trait or speech commanded or prohibited — not the number of verses that command or prohibit it. A mitzvah repeated in several verses is still one mitzvah, repeated for emphasis, unless the received tradition assigns the repetition new content.",
  "The Torah's commands address four things — beliefs, actions, character traits and speech. Love of one's neighbor (\"ואהבת לרעך כמוך\") is the command of a trait; its many applications in different verses do not multiply it into many mitzvos.",
  "והוא אמרו ואהבת לרעך כמוך"),
 ("Verses that describe how a mitzvah is to be performed — its materials and preparations (hakdamos) — are not themselves mitzvos. Only the end act the Torah commands is counted.",
  "\"ולקחת סלת ואפית אותה\" — \"You shall take fine flour and bake it\" (Leviticus 24:5): neither taking the flour nor baking it is a mitzvah; the mitzvah is the showbread set before Hashem always (Exodus 25:30). Likewise the oil of Exodus 27:20 is a preparation — the mitzvah is kindling the lamps regularly — and \"take the spices\" (Exodus 30:34) prepares for the mitzvah of the daily incense.",
  "ולקחת סלת ואפית אותה"),
 ("When one mitzvah is made up of several components that must combine, the components are not counted separately; the combined whole is one mitzvah.",
  "The lulav has four species — etrog, palm branch, myrtle and willow (Leviticus 23:40) — and no one of them is a separate mitzvah. So too the items of the metzora's purification (two birds, cedar wood, hyssop, scarlet wool, living water, an earthen vessel, shaving) are parts of the single mitzvah of purifying the metzora.",
  "כמו מצות לולב שהוא ארבעה מינים"),
 ("Similar to the previous principle, but about a commanded work: when the Torah commands a task and then describes how it is done, each step of the description is not a separate mitzvah. The whole prescribed procedure is one mitzvah.",
  "\"ועשו לי מקדש\" — \"And let them make Me a sanctuary\" (Exodus 25:8) — is one positive commandment; the Torah's long description of the Mishkan's parts does not make each part a mitzvah. Likewise each korban: slaughtering, flaying, sprinkling the blood, burning the fats, the meal and wine libations — the entire procedure of the olah is one mitzvah, and of the chatas one mitzvah.",
  "כמו ועשו לי מקדש, שזה מצות עשה אחת"),
 ("A mitzvah that recurs on many days is still one mitzvah; the count does not grow with the calendar. But the converse error is also rejected: distinct occasions' offerings are not collapsed into a single mitzvah either.",
  "The mussaf of Rosh Chodesh is one mitzvah, and the mussaf of each festival is one mitzvah, though each recurs many times. The Rambam criticizes those who went to the other extreme and counted all the mussafim — Shabbos, Rosh Chodesh and the festivals — as one single commandment.",
  "שמוסף ראש חדש היא מצוה אחת וכן מוסף כל מועד ומועד"),
 ("The punishments the Torah assigns are carried out by the court, and that carrying-out is itself counted among the positive commandments — but by category of punishment, not once per offense. Otherwise every transgression punishable by lashes or stoning would spawn its own \"mitzvah\" and the positive commandments would number over four hundred.",
  "We count the types of punishment only: stoning, burning, beheading and strangling — four mitzvos; lashes — one mitzvah; and likewise the sacrifice types (fixed chatas, definite asham, doubtful asham, variable oleh v'yored), not a separate mitzvah for each sin that incurs them.",
  "לא נמנה במיתות זולתי מין העונש והוא סקילה שרפה הרג וחנק"),
]

out = ["# The Fourteen Shorashim — the Rambam's Rules for Counting the Mitzvos", "",
 "Before listing the 613, the Rambam sets down fourteen principles (shorashim, \"roots\") that decide what may enter the count. Each entry below gives the Rambam's own Hebrew title (verbatim, Sefer HaMitzvot, Warsaw 1883, as frozen in step1/sources), a plain-English explanation, and the example the Rambam himself uses in that shoresh.",
 f"Source: step1/sources/sefer-hamitzvot-shorashim.json (frozen Sefaria response). Generated 2026-12-03.", ""]
for i, ((expl, ex, quote), title) in enumerate(zip(CONTENT, TITLES), 1):
    out.append(f"## Shoresh {i}")
    out.append("")
    out.append(f"**The Rambam's title:** {title}")
    out.append("")
    out.append(f"**The principle:** {expl}")
    out.append("")
    out.append(f"**The Rambam's example:** {ex}")
    out.append("")
    out.append(f"> {quote}")
    out.append("")
out.append("---")
out.append("")
out.append("**What the Shorashim are for.** The Rambam wrote Sefer HaMitzvos to fix the count of the 613, and he saw that those who counted before him — above all the tradition descending from the Bahag — had repeatedly fallen into the same errors: counting rabbinic laws, derived laws, temporary commands, general exhortations, reasons, details, parts and repetitions as if each were an independent mitzvah. So before he lists a single mitzvah, his introduction lays down these fourteen rules of counting and defends each one from the verses and the Sages' words. Every mitzvah in his Positive and Negative lists is there because it passed these tests, and every exclusion in the lists can be traced back to one of them. The Shorashim are, in effect, the constitution of the count: the 613 are the roots that remain when the rules are applied.")
out.append("")
(BASE / "shorashim-guide.md").write_text("\n".join(out))
print("guide built")
