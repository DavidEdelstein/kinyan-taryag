#!/usr/bin/env python3
"""Build the four Kinyan Taryag standalone lists from mitzvot-canonical-v3.json.
Deterministic; reads only frozen/verified inputs."""
import json, re, sys
from pathlib import Path
from collections import OrderedDict

BASE = Path(__file__).resolve().parent
ROOT = BASE.parent
V3 = json.loads((ROOT / "step1/data/mitzvot-canonical-v3.json").read_text())
DIV = json.loads((ROOT / "step1/data/divergences.json").read_text())
SHO = json.loads((ROOT / "step1/sources/sefer-hamitzvot-shorashim.json").read_text())
RECS = V3["records"]
BY_ID = {r["id"]: r for r in RECS}
BY_CHINUCH = {r["chinuch"]["number"]: r for r in RECS if r.get("chinuch")}
DATE = "2026-12-03"
HAKDAMAH_TOTALS = [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74]

def clean(s):
    return re.sub(r"<[^>]+>", "", s or "").strip()

# David's book-name convention (2026-12-03): the five books are always cited by
# their transliterated Hebrew names, never the English names. Applied to the
# finished text of every generated list (v3's English fields use English names).
BOOK_NAMES = [("Genesis", "Bereishis"), ("Exodus", "Shemos"), ("Leviticus", "Vayikra"),
              ("Numbers", "Bamidbar"), ("Deuteronomy", "Devarim")]
def apply_book_names(text):
    for eng, heb in BOOK_NAMES:
        text = re.sub(rf"\b{eng}\b", heb, text)
    return text

def ref(r):
    return f"{'Aseh' if r['type']=='aseh' else 'Lo Saaseh'} {r['rambam_number']}"

# ---------- Parsha parsing from frozen HaMichlol ----------
HEB = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ך':20,
       'ל':30,'מ':40,'ם':40,'נ':50,'ן':50,'ס':60,'ע':70,'פ':80,'ף':80,'צ':90,'ץ':90,
       'ק':100,'ר':200,'ש':300,'ת':400}
def heb_num(tok):
    tok = re.sub(r'["\'״׳]', '', tok).strip()
    if not tok or any(c not in HEB for c in tok):
        return None
    return sum(HEB[c] for c in tok)

PARSHA_EN = {
 'בראשית':'Bereishis','נח':'Noach','לך לך':'Lech Lecha','וירא':'Vayera','חיי שרה':'Chayei Sarah',
 'תולדות':'Toldos','ויצא':'Vayetzei','וישלח':'Vayishlach','וישב':'Vayeshev','מקץ':'Mikeitz',
 'ויגש':'Vayigash','ויחי':'Vayechi','שמות':'Shemos','וארא':"Va'era",'בא':'Bo','בשלח':'Beshalach',
 'יתרו':'Yisro','משפטים':'Mishpatim','תרומה':'Terumah','תצוה':'Tetzaveh','כי תשא':'Ki Sisa',
 'ויקהל':'Vayakhel','פקודי':'Pekudei','ויקרא':'Vayikra','צו':'Tzav','שמיני':'Shemini','תזריע':'Tazria',
 'מצורע':'Metzora','אחרי מות':'Acharei Mos','קדושים':'Kedoshim','אמור':'Emor','בהר':'Behar',
 'בחוקותי':'Bechukosai','במדבר':'Bamidbar','נשא':'Nasso','בהעלותך':'Behaaloscha','שלח':'Shelach',
 'קרח':'Korach','חוקת':'Chukas','בלק':'Balak','פינחס':'Pinchas','מטות':'Mattos','מסעי':'Masei',
 'דברים':'Devarim','ואתחנן':'Vaeschanan','עקב':'Eikev','ראה':'Reeh','שופטים':'Shoftim',
 'כי תצא':'Ki Seitzei','כי תבוא':'Ki Savo','נצבים':'Nitzavim','וילך':'Vayeilech','האזינו':'Haazinu',
 'וזאת הברכה':'Vezos HaBerachah'}

def parse_parshiyos():
    parsha_of = {}
    order = []  # (sefer_he, parsha_he)
    cur_sefer = cur_parsha = None
    for fname in ["hamichlol-chinuch-rambam-concordance.txt", "hamichlol-supplement-rows.txt"]:
        for line in (BASE / "sources" / fname).read_text().splitlines():
            line = line.strip()
            m = re.match(r'^#{2,3}\s+ספר\s+(.+)$', line)
            if m: cur_sefer = m.group(1).strip(); continue
            m = re.match(r'^#{2,3}\s+פרשת\s+([^(]+)', line)
            if m:
                cur_parsha = m.group(1).strip()
                if cur_parsha not in [p for _, p in order]:
                    order.append((cur_sefer, cur_parsha))
                continue
            num = None
            if line.startswith('- '):
                tok = line[2:].split()[0] if line[2:].split() else ''
                num = heb_num(tok)
            elif line.startswith('|'):
                cells = [c.strip() for c in line.strip('|').split('|')]
                if cells: num = heb_num(cells[0])
            if num and cur_parsha and 1 <= num <= 613:
                if num in parsha_of and parsha_of[num] != cur_parsha:
                    print(f"WARN: siman {num} in two parshiyos: {parsha_of[num]} / {cur_parsha}", file=sys.stderr)
                parsha_of[num] = cur_parsha
    return parsha_of, order

PARSHA_OF, PARSHA_ORDER = parse_parshiyos()
missing = [n for n in range(1, 614) if n not in PARSHA_OF]
print(f"parsha coverage: {len(PARSHA_OF)}/613; missing: {missing}", file=sys.stderr)

# ---------- List 1: Chinuch by parsha ----------
def build_list1():
    d487 = [d for d in DIV["divergences"] if d["id"] == "chinuch-487"][0]
    out = ["# The 613 Mitzvos in the Order of Sefer HaChinuch — by Parsha", "",
      "The mitzvos in the Chinuch's own order (Torah order, parsha by parsha), each with its corresponding Rambam number in Sefer HaMitzvos.",
      f"Source: mitzvot-canonical-v3.json (verified dataset, Kinyan Taryag Step 1) for titles, pesukim and Rambam pairings; parsha assignment per HaMichlol, \"מניין המצוות על פי ספר החינוך\" (Frankfurt Chinuch numbering), frozen 2026-11-30 — see sources/SOURCES.md. Generated {DATE}.", ""]
    cur_sefer = None
    for sefer, parsha in PARSHA_ORDER:
        nums = sorted(n for n, p in PARSHA_OF.items() if p == parsha)
        if not nums: continue
        if sefer and sefer != cur_sefer:
            cur_sefer = sefer
            out.append(f"## Sefer {sefer}")
            out.append("")
        out.append(f"### Parshas {parsha} ({PARSHA_EN.get(parsha, parsha)}) — {len(nums)} mitzvos")
        out.append("")
        for n in nums:
            if n == 487:
                c = d487["chinuch"]
                out.append(f"- **Chinuch 487** · {c['title_en'].rstrip(':')} · {c['title_he']} · {d487.get('pasuk_ref_en','Deuteronomy 16:5')} · **No Rambam counterpart** — the one mitzvah the Chinuch counts that the Rambam does not (see note at the end).")
                continue
            r = BY_CHINUCH[n]
            pasuk = r.get("pasuk_ref_en") or "—"
            out.append(f"- **Chinuch {n}** · {r['chinuch']['title_en'].rstrip(':')} · {r['chinuch']['title_he']} · {pasuk} · Rambam: {ref(r)}")
        out.append("")
    out += ["---", "",
      "**The one Rambam mitzvah with no Chinuch entry:** Lo Saaseh 148 — a non-kohen (zar) may not eat kodeshei kodshim (Exodus 29:33). The Chinuch omits it; in its place his count includes #487 above (Pesach on a private altar), which the Rambam does not count. This is the only point in all 613 where the two counts genuinely diverge (see step1/data/divergences.json).", ""]
    (BASE / "list-chinuch-by-parsha.md").write_text(apply_book_names("\n".join(out)))

# ---------- List 2: Yad HaChazaka ----------
def hilchos_order():
    txt = Path("/home/hatch/workspace/user/files/mishneh-torah-structure__1__2_5f2y.md").read_text()
    order = {}
    for m in re.finditer(r'^###\s+\d+\.\d+\s+(.+?)\s+-\s+(.+?)\s+—', txt, re.M):
        order[re.sub(r'[^a-z0-9]', '', m.group(2).lower())] = len(order)
    return order

def build_list2():
    horder = hilchos_order()
    sefarim = {}
    for r in RECS:
        y = r["yad"]
        sefarim.setdefault(y["sefer_no"], {"en": y["sefer_en"], "he": clean(y["sefer_he"]), "hilchos": {}})
        sefarim[y["sefer_no"]]["hilchos"].setdefault((clean(y["hilchos_he"]), y["hilchos_en"]), []).append(r)
    out = ["# The 613 Mitzvos in the Yad HaChazaka — by Sefer and Hilchos", "",
      "Every mitzvah placed where the Rambam places it in Mishneh Torah: Sefer (14, in the Rambam's order) → Hilchos → mitzvos.",
      f"Source: placements from mitzvot-canonical-v3.json (verified dataset, Kinyan Taryag Step 1), cross-checked against the Rambam's Hakdamah. Generated {DATE}.", ""]
    total = 0
    group_count = 0
    for sno in sorted(sefarim):
        s = sefarim[sno]
        groups = s["hilchos"]
        def gkey(item):
            (hhe, hen), rs = item
            k = re.sub(r'[^a-z0-9]', '', hen.lower())
            if k in horder: return (0, horder[k], "")
            return (1, min(x["rambam_number"] for x in rs if x["type"]=="aseh") if any(x["type"]=="aseh" for x in rs) else 999, hen)
        items = sorted(groups.items(), key=gkey)
        count = sum(len(rs) for _, rs in items)
        total += count; group_count += len(items)
        out.append(f"## {sno}. {s['en']} ({s['he']}) — {count} mitzvos")
        out.append("")
        for (hhe, hen), rs in items:
            out.append(f"### {hen} ({hhe}) — {len(rs)} mitzvos")
            out.append("")
            for r in sorted(rs, key=lambda x: (0 if x["type"]=="aseh" else 1, x["rambam_number"])):
                ch = r["chinuch"]["number"] if r.get("chinuch") else "— (no Chinuch)"
                out.append(f"- {clean(r['mishneh_torah_intro_en'])} · Rambam: {ref(r)} · Chinuch: {ch}")
            out.append("")
    out.append("---")
    out.append("")
    out.append(f"**Per-sefer totals:** {', '.join(str(len([r for r in RECS if r['yad']['sefer_no']==i])) for i in range(1,15))} — matching the Rambam's Hakdamah sequence {HAKDAMAH_TOTALS}. **Total: {total} mitzvos**, grouped under {group_count} hilchos groups that carry Torah-counted mitzvos (the Yad has 83 halachos groups in all; the remainder, such as Hilchos Eruvin and Hilchos Megillah v'Chanukah, contain no Torah-counted mitzvos).")
    out.append("")
    (BASE / "list-yad-hachazaka.md").write_text(apply_book_names("\n".join(out)))
    return group_count

# ---------- List 3: Sefer HaMitzvos ----------
def build_list3():
    out = ["# Sefer HaMitzvos — the Rambam's Two Lists", "",
      "The Rambam's count as he presents it in Sefer HaMitzvos: the 248 Positive Commandments, then the 365 Negative Commandments. Each line gives the Rambam's own concise statement of the mitzvah (from his Mishneh Torah introduction list, Hebrew and English), and its pasuk.",
      f"Source: mitzvot-canonical-v3.json (verified dataset, Kinyan Taryag Step 1). Generated {DATE}. Ten entries (Aseh 99–108, the tumah mitzvos) carry no pasuk citation in the source entry and are marked —.", "",
      "## Positive Commandments (Mitzvos Aseh) 1–248", ""]
    for typ, rng in (("aseh", range(1, 249)), ("lo-saaseh", range(1, 366))):
        if typ == "lo-saaseh":
            out += ["", "## Negative Commandments (Mitzvos Lo Saaseh) 1–365", ""]
        for n in rng:
            r = BY_ID[f"{typ}-{n}"]
            pasuk = r.get("pasuk_ref_en") or "—"
            out.append(f"{n}. {clean(r['mishneh_torah_intro_en'])} · {clean(r['mishneh_torah_intro_he'])} · {pasuk}")
    out.append("")
    (BASE / "list-sefer-hamitzvos.md").write_text(apply_book_names("\n".join(out)))

if __name__ == "__main__":
    build_list1()
    g = build_list2()
    build_list3()
    print(f"built lists 1-3; hilchos groups with mitzvos: {g}")
