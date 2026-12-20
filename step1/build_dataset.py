#!/usr/bin/env python3
"""Build the canonical Taryag dataset (v2) from the frozen Sefaria sources.

Inputs (all frozen / read-only):
  step1/sources/sefer-hamitzvot-{positive,negative}.json — Rambam numbering
      + descriptions (Sefer HaMitzvot lists).
  step1/sources/mishneh-torah-{positive,negative}.json — Rambam's list as
      served by Sefaria under the Mishneh Torah title. NOTE: this list is
      in Sefer-HaMitzvot number order (position N = mitzvah N), NOT in Yad
      order — verified by inspection (position 10 = Shema = Aseh 10;
      position 19 = Birkas HaMazon = Aseh 19). Used for the concise
      statement + pasuk citation of each mitzvah, and as evidence.
  step1/sources/sefer-hamitzvot-links.json — Sefaria link graph per
      Sefer HaMitzvot entry. Supplies, where present:
        * the exact Sefer HaChinukh siman (gold-standard Chinuch match)
        * the exact Mishneh Torah hilchos location ("Mishneh Torah, X n")
  step1/sources/sefer-hachinuch.json — Chinuch texts (similarity fallback
      for records with no Chinuch link; titles for matched records).
  ~/workspace/user/files/mishneh-torah-structure__1__2_5f2y.md — inherited
      draft, cross-check ONLY: per-hilchos mitzvah counts (used as
      capacity constraints for fallback placement) and per-hilchos
      description bullets (similarity fallback for records with no
      Mishneh Torah link). No text is copied from it into records.

Derivation rules:
  * Chinuch: Sefaria link if present; else text-similarity match
    (Hebrew + English, polarity-constrained, threshold + margin rules);
    else null + flag with the best rejected candidate as a review hint.
    Where link and similarity disagree, the link wins and a flag records
    the disagreement.
  * Yad placement: Sefaria link if exactly one hilchos title; if several
    titles or none, a capacity-constrained similarity choice among the
    draft's hilchos bullets, flagged with its method. Link placements
    that exceed a draft per-hilchos count are honored (source beats
    draft) and flagged as capacity conflicts.
Output: step1/data/mitzvot-canonical.json
"""
import json, re, os
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
STRUCTURE_MD = os.path.expanduser(
    '~/workspace/user/files/mishneh-torah-structure__1__2_5f2y.md')
EXPECTED_SEFER_TOTALS = [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74]

# Sefaria's translated Mishneh Torah hilchos titles -> draft hilchos_en key
SEFARIA_TITLE_TO_DRAFT = {
    'Foundations of the Torah': 'Yesodei HaTorah',
    'Human Dispositions': "De'os",
    'Torah Study': 'Talmud Torah',
    'Foreign Worship and Customs of the Nations': 'Avodah Zarah',
    'Repentance': 'Teshuvah',
    'Reading the Shema': "Kri'as Shema",
    'Prayer and the Priestly Blessing': "Tefilah u'Virkas Kohanim",
    'Tefillin, Mezuzah and the Torah Scroll': 'Tefillin, Mezuzah, v\'Sefer Torah',
    'Fringes': 'Tzitzis',
    'Blessings': 'Berachos',
    'Circumcision': 'Milah',
    'Sabbath': 'Shabbos',
    'Rest on the Tenth of Tishrei': 'Shevisas Asor',
    'Rest on a Holiday': 'Yom Tov',
    'Leavened and Unleavened Bread': "Chametz u'Matzah",
    'Shofar, Sukkah and Lulav': "Shofar v'Sukkah v'Lulav",
    'Sheqel Dues': 'Shekalim',
    'Sanctification of the New Month': 'Kiddush HaChodesh',
    'Fasts': 'Taaniyos',
    'Marriage': 'Ishus',
    'Divorce': 'Geirushin',
    'Levirate Marriage and Release': "Yibum va'Chalitzah",
    'Virgin Maiden': "Na'arah Betulah",
    'Woman Suspected of Infidelity': 'Sotah',
    'Forbidden Intercourse': 'Issurei Biah',
    'Forbidden Foods': "Ma'akhalos Assuros",
    'Ritual Slaughter': 'Shechitah',
    'Oaths': 'Shevuos',
    'Vows': 'Nedarim',
    'Nazariteship': 'Nezirus',
    'Appraisals and Devoted Property': 'Erachin',
    'Diverse Species': 'Kilayim',
    'Gifts to the Poor': 'Matnos Aniyim',
    'Heave Offerings': 'Terumos',
    'Tithes': "Ma'aser",
    "Second Tithes and Fourth Year's Fruit": "Ma'aser Sheni v'Neta Reva'i",
    'First Fruits and other Gifts to Priests Outside the Sanctuary': 'Bikkurim',
    'Sabbatical Year and the Jubilee': 'Shemi' + 'tt' + "ah v'Yovel",  # draft spells "Shemitah" with double-t
    'The Chosen Temple': 'Beis HaBechirah',
    'Vessels of the Sanctuary and Those Who Serve Therein': "K'lei HaMikdash",
    'Admission into the Sanctuary': "Bi'as HaMikdash",
    'Things Forbidden on the Altar': 'Issurei HaMizbe\'ach',
    'Sacrificial Procedure': "Ma'aseh HaKorbanos",
    'Daily Offerings and Additional Offerings': "Temidin u'Musafin",
    'Sacrifices Rendered Unfit': 'Pesulei HaMukdashin',
    'Service on the Day of Atonement': 'Avodas Yom HaKippurim',
    'Trespass': "Me'ilah",
    'Paschal Offering': 'Korban Pesach',
    'Festival Offering': 'Chagigah',
    'Firstlings': 'Bechoros',
    'Offerings for Unintentional Transgressions': 'Shegagos',
    'Offerings for Those with Incomplete Atonement': 'Mechusrei Kapparah',
    'Substitution': 'Temurah',
    'Defilement by a Corpse': 'Tumas Mes',
    'Red Heifer': 'Parah Adumah',
    'Defilement by Leprosy': 'Tumas Tzara\'as',
    'Those Who Defile Bed or Seat': "Metamei Mishkav u'Moshav",
    'Other Sources of Defilement': "She'ar Avos HaTumos",
    'Defilement of Foods': 'Tumas Ochalin',
    'Immersion Pools': 'Mikvaos',
    'Damages to Property': 'Nizkei Mamon',
    'Theft': 'Geneivah',
    'Robbery and Lost Property': "Gezeilah v'Avedah",
    'One Who Injures a Person or Property': "Chovel u'Mazik",
    'Murderer and the Preservation of Life': "Rotzeach u'Shmiras Nefesh",
    'Sales': 'Mechirah',
    'Slaves': 'Avadim',
    'Hiring': 'Sechirus',
    'Borrowing and Deposit': "Sheilah u'Pikadon",
    'Creditor and Debtor': "Malveh v'Loveh",
    'Plaintiff and Defendant': "To'en v'Nit'an",
    'Inheritances': 'Nachalos',
    'The Sanhedrin and the Penalties within Their Jurisdiction': 'Sanhedrin',
    'Testimony': 'Edus',
    'Rebels': 'Mamrim',
    'Mourning': 'Evel',
    'Kings and Wars': "Melachim u'Milchamoteihem",
}


def load_versions(fname):
    d = json.load(open(os.path.join(SRC, fname)))
    return {v['language']: v['text'] for v in d['versions']}


def clean(s):
    s = re.sub(r'<[^>]+>', '', s or '')
    return re.sub(r'\s+', ' ', s).strip()


# ------------------------------------------------------------------ sources
shm_pos = load_versions('sefer-hamitzvot-positive.json')
shm_neg = load_versions('sefer-hamitzvot-negative.json')
mt_pos = load_versions('mishneh-torah-positive.json')
mt_neg = load_versions('mishneh-torah-negative.json')
chinuch = load_versions('sefer-hachinuch.json')
LINKS = json.load(open(os.path.join(SRC, 'sefer-hamitzvot-links.json')))
assert len(shm_pos['he']) == 248 and len(shm_neg['he']) == 365
assert len(mt_pos['he']) == 248 and len(mt_neg['he']) == 370
assert len(chinuch['he']) == 613 and len(LINKS) == 613

# ------------------------------------------------- structure draft (x-check)
def parse_structure():
    books, hilchos, current = {}, [], None
    for line in open(STRUCTURE_MD, encoding='utf-8'):
        m = re.match(r'## Book (\d+):\s*(.+?)\s*-\s*(.+?)\s*\(', line)
        if m:
            books[int(m.group(1))] = (clean(m.group(2)), m.group(3).strip())
            continue
        m = re.match(r'### (\d+)\.(\d+)\s*(.+?)\s*-\s*(.+?)\s*[—(]\s*(.*)', line)
        if m:
            rest = m.group(5)
            if 'rabbinic' in rest or '0 distinct' in rest:
                npos = nneg = 0
            else:
                mp = re.search(r'(\d+) positive', rest)
                mn = re.search(r'(\d+) negative', rest)
                npos = int(mp.group(1)) if mp else 0
                nneg = int(mn.group(1)) if mn else 0
            current = {'sefer_no': int(m.group(1)),
                       'sefer_he': books[int(m.group(1))][0],
                       'sefer_en': books[int(m.group(1))][1],
                       'hilchos_he': clean(m.group(3)),
                       'hilchos_en': m.group(4).strip(),
                       'n_pos': npos, 'n_neg': nneg, 'bullets': []}
            hilchos.append(current)
            continue
        if current is not None and line.startswith('- '):
            current['bullets'].append(clean(line[2:]))
    return hilchos


HILCHOS = parse_structure()
assert sum(h['n_pos'] for h in HILCHOS) == 248
assert sum(h['n_neg'] for h in HILCHOS) == 365
BY_DRAFT_NAME = {}
for h in HILCHOS:
    key = re.sub(r'^Hilchos\s+', '', h['hilchos_en'].split('—')[0].strip())
    h['draft_key'] = key
    BY_DRAFT_NAME[key] = h
missing_alias = [t for t in SEFARIA_TITLE_TO_DRAFT.values() if t not in BY_DRAFT_NAME]
assert not missing_alias, f'alias targets not in draft: {missing_alias}'

# ---------------------------------------------------------------- links
def extract_links(polarity, num):
    kind = 'Positive Commandments' if polarity == 'aseh' else 'Negative Commandments'
    ls = LINKS.get(f'Sefer HaMitzvot, {kind} {num}') or []
    chinuch_no, mt_refs = None, []
    if isinstance(ls, list):
        for L in ls:
            r = L.get('ref', '')
            m = re.match(r'^Sefer HaChinukh (\d+)$', r)
            if m:
                chinuch_no = int(m.group(1))
            m = re.match(r'^Mishneh Torah, (.+?) (\d+)(?::.*)?$', r)
            if m and m.group(1) not in ('Positive Mitzvot', 'Negative Mitzvot'):
                mt_refs.append(r)
    titles = []
    for r in mt_refs:
        t = re.match(r'^Mishneh Torah, (.+?) \d+', r).group(1)
        if t not in titles:
            titles.append(t)
    return chinuch_no, mt_refs, titles


# ------------------------------------------------------------- pasuk refs
def pasuk_en(mt_en, shm_en):
    m = re.search(r'\[([A-Z][A-Za-z ]+\d+:\d+[^\]]*)\]', mt_en or '')
    if m:
        return m.group(1).strip()
    m = re.search(r'\(([A-Z][A-Za-z ]+\d+:\d+[^)]*)\)', shm_en or '')
    return m.group(1).strip() if m else None


HE_BOOKS = r'(בראשית|שמות|ויקרא|במדבר|דברים)'
HE_NUM = r'[א-ת]{1,3}"?[א-ת]?'
def he_citation(text):
    if not text:
        return None
    m = re.search(r'\(\s*' + HE_BOOKS + r'[\s,]+(' + HE_NUM + r')[\s,]+(' + HE_NUM + r')\s*\)',
                  clean(text))
    if m:
        return (m.group(1), m.group(2).replace('"', ''), m.group(3).replace('"', ''))
    return None


def pasuk_he(mt_he):
    cit = he_citation(mt_he)
    return ' '.join(cit) if cit else None


# ------------------------------------------------------- similarity engine
NIKUD = re.compile(r'[\u0591-\u05c7]')
PUNCT = re.compile(r'[.,:;()\[\]{}<>/\\|–—\-"״\'׳*+]')
STOP = set('''מצוה מצות היא אשר צונו הצווי שהזהירנו שנאמר אמרו יתעלה הוא זו זה כל על של מן
את לא שלא להיות לעשות שיעשה והוא בה בו לו לה שם אין יש כמו כבר התבאר והם אלה עשה תעשה
שנצטוינו נצטוינו מצווה המצוה הזאת זאת אחד אחת שני שלשה'''.split())
FINALS = str.maketrans('םןףץך', 'מנפצכ')
EN_STOP = set('''the of to and a an in on that it is are be we he his her their our you your
shall not commanded commandment mitzvah god lord as it stated says saying from with for
by at this these those which who whom when where'''.split())


def stem(w):
    w = w.translate(FINALS)
    if len(w) >= 5 and w[0] in 'והלבכשמ':
        w = w[1:]
    if len(w) >= 4 and (w.endswith('ים') or w.endswith('ות')):
        w = w[:-2]
    if len(w) >= 4 and w.endswith('ה'):
        w = w[:-1]
    if len(w) >= 3 and w[-1] in 'יו':
        w = w[:-1]
    return w


def norm_tokens(text, limit=None):
    t = clean(text)
    if limit:
        t = t[:limit]
    t = NIKUD.sub('', t)
    t = PUNCT.sub(' ', t)
    out = set()
    for w in t.split():
        if len(w) > 1 and w not in STOP:
            out.add(w.translate(FINALS))
            out.add(stem(w))
    return out


def en_tokens(text, limit=None):
    t = clean(text).lower()
    if limit:
        t = t[:limit]
    t = re.sub(r'[^a-z ]', ' ', t)
    out = set()
    for w in t.split():
        if len(w) > 2 and w not in EN_STOP:
            out.add(w[:-1] if len(w) > 3 and w.endswith('s') else w)
    return out


def dice(a, b):
    if not a or not b:
        return 0.0
    return 2 * len(a & b) / (len(a) + len(b))


def chinuch_title(seg0):
    m = re.search(r'<b>(.*?)</b>', seg0 or '')
    return clean(m.group(1)) if m else None


def chinuch_polarity(title, seg0):
    t = NIKUD.sub('', clean(title or ''))
    body = NIKUD.sub('', clean(seg0 or ''))[:300]
    if t.startswith('שלא') or 'לא תעשה' in t or 'מצות לא תעשה' in body[:120]:
        return 'lo-saaseh'
    if 'לא תעשה' in body[:120] and 'מצות עשה' not in body[:120]:
        return 'lo-saaseh'
    if t.startswith('מצות') or t.startswith('מצוה') or 'מצות עשה' in body[:120]:
        return 'aseh'
    if t.startswith('ש') and not t.startswith('שלא'):
        return 'aseh'
    return None


chinuch_info = []
for i, segs in enumerate(chinuch['he']):
    seg0 = segs[0] if segs else ''
    en_segs = chinuch['en'][i]
    en_seg0 = en_segs[0] if en_segs else ''
    title = chinuch_title(seg0)
    chinuch_info.append({
        'number': i + 1, 'title_he': title,
        'title_en': chinuch_title(en_seg0),
        'polarity': chinuch_polarity(title, seg0),
        'title_tokens': norm_tokens(title or ''),
        'body_tokens': norm_tokens(seg0, limit=350),
        'en_title_tokens': en_tokens(chinuch_title(en_seg0) or ''),
        'en_body_tokens': en_tokens(en_seg0, limit=350),
        'citation': he_citation(seg0),
    })

# ------------------------------------------------------------- build records
records = []
for polarity, shm, mt, total in [('aseh', shm_pos, mt_pos, 248),
                                 ('lo-saaseh', shm_neg, mt_neg, 365)]:
    for i in range(total):
        shm_he, shm_en = shm['he'][i][0], shm['en'][i][0]
        mt_he, mt_en = mt['he'][i], mt['en'][i]
        link_chinuch, mt_refs, mt_titles = extract_links(polarity, i + 1)
        records.append({
            'id': f'{polarity}-{i + 1}',
            'type': polarity,
            'rambam_number': i + 1,
            'description_he': clean(shm_he),
            'description_en': clean(shm_en),
            'mishneh_torah_intro_he': clean(mt_he),
            'mishneh_torah_intro_en': clean(mt_en),
            'pasuk_ref_en': pasuk_en(mt_en, shm_en),
            'pasuk_ref_he': pasuk_he(mt_he),
            'yad': None,
            'chinuch': None,
            'evidence': {
                'sefer_hamitzvot_he': shm_he,
                'mishneh_torah_intro_he': mt_he,
                'sefaria_link_mishneh_torah': mt_refs[0] if mt_refs else None,
                'sefaria_link_chinuch': (f'Sefer HaChinukh {link_chinuch}'
                                         if link_chinuch else None),
            },
            '_link_chinuch': link_chinuch,
            '_mt_refs': mt_refs, '_mt_titles': mt_titles,
            '_mt_tokens': norm_tokens(mt_he),
            '_body_tokens': norm_tokens(mt_he + ' ' + shm_he[:260]),
            '_en_mt_tokens': en_tokens(mt_en),
            '_en_body_tokens': en_tokens(mt_en + ' ' + shm_en[:260]),
            '_en_text': mt_en + ' ' + shm_en[:260],
            '_citation': he_citation(mt_he),
            'flags': [],
        })

# ------------------------------------------- Chinuch: similarity candidates
pairs = []
for c in chinuch_info:
    for ri, r in enumerate(records):
        if c['polarity'] is not None and c['polarity'] != r['type']:
            continue
        he_score = 0.55 * dice(c['title_tokens'], r['_mt_tokens']) \
            + 0.45 * dice(c['body_tokens'], r['_body_tokens'])
        en_score = 0.55 * dice(c['en_title_tokens'], r['_en_mt_tokens']) \
            + 0.45 * dice(c['en_body_tokens'], r['_en_body_tokens'])
        if he_score < 0.05 and en_score < 0.05:
            continue
        cit = bool(c['citation'] and r['_citation'] and c['citation'][:2] == r['_citation'][:2])
        cit_book = bool(c['citation'] and r['_citation'] and c['citation'][0] == r['_citation'][0])
        score = 0.45 * he_score + 0.55 * en_score + (0.20 if cit else 0.05 if cit_book else 0.0)
        if score >= 0.20:
            pairs.append((score, c['number'], ri, cit))
pairs.sort(key=lambda p: -p[0])
by_chinuch = {}
for score, cno, ri, cit in pairs:
    by_chinuch.setdefault(cno, []).append((score, ri, cit))
sim_match = {}   # chinuch_no -> (record_idx, score)
used_records = set()
for score, cno, ri, cit in pairs:
    if cno in sim_match or ri in used_records:
        continue
    lst = by_chinuch[cno]
    second = lst[1][0] if len(lst) > 1 and lst[1][1] != ri else 0.0
    if not cit and (score - second) < 0.04:
        continue
    sim_match[cno] = (ri, score)
    used_records.add(ri)

# ------------------------------------------- Chinuch: links win, sim fills
flags = []
link_chinuch_used = set()
for ri, r in enumerate(records):
    lc = r['_link_chinuch']
    if lc:
        link_chinuch_used.add(lc)
        c = chinuch_info[lc - 1]
        r['chinuch'] = {'number': lc, 'title_he': c['title_he'],
                        'title_en': c['title_en'], 'method': 'sefaria-link'}
        if lc in sim_match and sim_match[lc][0] != ri:
            other = records[sim_match[lc][0]]['id']
            r['flags'].append({'field': 'chinuch',
                               'issue': f'Sefaria link gives Chinuch {lc}, but text-similarity '
                                        f'matched that siman to {other}; link used — review'})
            flags.append({'record': r['id'], **r['flags'][-1]})
for cno, (ri, score) in sim_match.items():
    r = records[ri]
    if r['chinuch'] is None and cno not in link_chinuch_used:
        c = chinuch_info[cno - 1]
        r['chinuch'] = {'number': cno, 'title_he': c['title_he'],
                        'title_en': c['title_en'], 'method': 'text-similarity',
                        'match_score': round(score, 3)}
best_hint = {}
for score, cno, ri, cit in pairs:
    if records[ri]['chinuch'] is None and chinuch_info[cno - 1]['number'] not in \
            {x['chinuch']['number'] for x in records if x['chinuch']}:
        if ri not in best_hint or score > best_hint[ri][0]:
            best_hint[ri] = (score, cno)
for ri, r in enumerate(records):
    if r['chinuch'] is None:
        flag = {'field': 'chinuch',
                'issue': 'no Chinuch link in Sefaria link graph and no confident '
                         'text-similarity match'}
        if ri in best_hint:
            s, cno = best_hint[ri]
            flag['best_candidate'] = {'chinuch': cno,
                                      'title_he': chinuch_info[cno - 1]['title_he'],
                                      'score': round(s, 3)}
        r['flags'].append(flag)
        flags.append({'record': r['id'], **flag})
matched_chinuch = {r['chinuch']['number'] for r in records if r['chinuch']}
for c in chinuch_info:
    if c['number'] not in matched_chinuch:
        flags.append({'record': None, 'field': 'chinuch',
                      'issue': f"Chinuch {c['number']} ({c['title_he']}) is not matched to "
                               f"any Rambam record (unmatched siman — may be a "
                               f"Chinuch-only counting difference or a matcher miss)"})

# ------------------------------------------------------- Yad placement
capacity = {(h['draft_key'], pol): h['n_pos' if pol == 'aseh' else 'n_neg']
            for h in HILCHOS for pol in ('aseh', 'lo-saaseh')}
bullet_tokens = {h['draft_key']: en_tokens(' '.join(h['bullets'])) for h in HILCHOS}


def place(r, h, method, link_ref=None):
    r['yad'] = {'sefer_no': h['sefer_no'], 'sefer_he': h['sefer_he'],
                'sefer_en': h['sefer_en'], 'hilchos_he': h['hilchos_he'],
                'hilchos_en': h['hilchos_en'], 'method': method,
                'link_ref': link_ref}
    capacity[(h['draft_key'], r['type'])] -= 1
    if capacity[(h['draft_key'], r['type'])] < 0:
        flag = {'field': 'yad',
                'issue': f"link-based placements in {h['hilchos_en']} exceed the draft's "
                         f"per-hilchos count for {r['type']} (capacity conflict — "
                         f"draft count may be wrong, or a link points to a secondary location)"}
        r['flags'].append(flag)
        flags.append({'record': r['id'], **flag})


def bullet_choice(r, candidate_keys):
    """Best candidate hilchos by English similarity to its draft bullets,
    preferring candidates with remaining capacity for this polarity."""
    scored = sorted(((dice(en_tokens(r['_en_text']), bullet_tokens[k]), k)
                     for k in candidate_keys), reverse=True)
    for s, k in scored:
        if capacity[(k, r['type'])] > 0:
            return BY_DRAFT_NAME[k], s
    return (BY_DRAFT_NAME[scored[0][1]], scored[0][0]) if scored else (None, 0.0)


# pass 1: exactly one linked hilchos title
for r in records:
    if len(r['_mt_titles']) == 1:
        t = r['_mt_titles'][0]
        place(r, BY_DRAFT_NAME[SEFARIA_TITLE_TO_DRAFT[t]], 'sefaria-link',
              link_ref=r['_mt_refs'][0])
# pass 2: several linked titles — capacity + similarity decides, flagged
for r in records:
    if len(r['_mt_titles']) > 1:
        keys = [SEFARIA_TITLE_TO_DRAFT[t] for t in r['_mt_titles']]
        h, s = bullet_choice(r, keys)
        place(r, h, 'sefaria-link-multiple', link_ref=r['_mt_refs'][0])
        flag = {'field': 'yad',
                'issue': f"multiple Mishneh Torah links {r['_mt_titles']}; placed in "
                         f"{h['hilchos_en']} by capacity/similarity (score {s:.2f}) — review"}
        r['flags'].append(flag)
        flags.append({'record': r['id'], **flag})
# pass 3: no link — bullet similarity over all hilchos, most confident
# records first; capacity-constrained, except that a dramatically stronger
# match may override capacity (flagged as a capacity conflict, same rule
# as for link placements: textual evidence beats the draft's counts).
all_keys = [h['draft_key'] for h in HILCHOS]
unplaced = [r for r in records if r['yad'] is None]
scored_all = {}
for r in unplaced:
    rt = en_tokens(r['_en_text'])
    scored_all[r['id']] = sorted(((dice(rt, bullet_tokens[k]), k) for k in all_keys),
                                 reverse=True)
unplaced.sort(key=lambda r: -scored_all[r['id']][0][0])
for r in unplaced:
    lst = scored_all[r['id']]
    best_s, best_k = lst[0]
    avail = next(((s, k) for s, k in lst if capacity[(k, r['type'])] > 0), None)
    if capacity[(best_k, r['type'])] > 0:
        h, s, override = BY_DRAFT_NAME[best_k], best_s, False
    elif avail and not (best_s >= 0.18 and best_s >= 1.8 * avail[0]):
        h, s, override = BY_DRAFT_NAME[avail[1]], avail[0], False
    else:
        h, s, override = BY_DRAFT_NAME[best_k], best_s, True
    place(r, h, 'bullet-similarity-fallback')
    flag = {'field': 'yad',
            'issue': f'no Mishneh Torah link in Sefaria link graph; placed in '
                     f"{h['hilchos_en']} by bullet similarity (score {s:.2f})"
                     + (' — overrode draft capacity on a much stronger match'
                        if override else '') + ' — review'}
    r['flags'].append(flag)
    flags.append({'record': r['id'], **flag})

# ------------------------------------------------------------- finalize
sefer_totals = Counter(r['yad']['sefer_no'] for r in records)
for r in records:
    for k in list(r.keys()):
        if k.startswith('_'):
            r.pop(k)
out = {
    'meta': {
        'project': 'Kinyan Taryag — Step 1 canonical dataset',
        'built': '2026-11-30',
        'sources': 'step1/sources/ (frozen Sefaria v3 responses + link graph, see SOURCES.md)',
        'records': len(records),
        'chinuch_matched': sum(1 for r in records if r['chinuch']),
        'chinuch_by_link': sum(1 for r in records
                               if r['chinuch'] and r['chinuch']['method'] == 'sefaria-link'),
        'yad_by_method': dict(Counter(r['yad']['method'] for r in records)),
        'per_sefer_totals': [sefer_totals[i] for i in range(1, 15)],
        'per_sefer_expected': EXPECTED_SEFER_TOTALS,
        'notes': 'Chinuch: Sefaria link graph where present, else text-similarity, '
                 'else flagged null. Yad placement: Sefaria link graph where present, '
                 'else capacity-constrained bullet similarity against the inherited '
                 'structure draft (cross-check only), flagged by method.',
    },
    'records': records,
    'flags': flags,
}
os.makedirs(os.path.join(HERE, 'data'), exist_ok=True)
with open(os.path.join(HERE, 'data', 'mitzvot-canonical.json'), 'w', encoding='utf-8') as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"records: {len(records)} | chinuch matched: {out['meta']['chinuch_matched']} "
      f"(by link: {out['meta']['chinuch_by_link']}) | yad methods: {out['meta']['yad_by_method']}")
print(f"per-sefer totals: {out['meta']['per_sefer_totals']}")
print(f"expected        : {EXPECTED_SEFER_TOTALS}")
print(f"flags: {len(flags)}")
