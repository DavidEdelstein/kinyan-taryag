#!/usr/bin/env python3
"""Step 1 errata pass: build data/mitzvot-canonical-v3.json from
data/mitzvot-canonical-v2.json (preserved unchanged), correcting the six
field-level defects documented in step2/STEP2-REPORT.md §6.

Root cause (verified against the frozen sources): the dataset builder
paired each record with the Mishneh Torah list entry at the same list
position. In three places the Hakdamah/Mishneh Torah list orders a pair
or triple differently from Sefer HaMitzvos, so the intro/pasuk fields
landed on the wrong record:

  * Mishneh Torah negative list order: Yom Kippur, Sukkot day 1,
    Shemini Atzeret (segments 326/327/328) vs Sefer HaMitzvos order
    327 Sukkot day 1, 328 Shemini Atzeret, 329 Yom Kippur.
  * Mishneh Torah negative list order: ransom-from-a-murderer
    (Num 35:31, segment 294), ransom-for-exile (Num 35:32, segment 295)
    vs Sefer HaMitzvos order 295 exile, 296 murderer.

Corrections take the topically matching frozen Mishneh Torah segment
(cleaned exactly as build_dataset.py cleaned it) — never the report's
say-so. Topic assertions below abort the run if a segment does not
match its record's Sefer HaMitzvos description.

aseh-245 is different: its pasuk_ref_en ('Leviticus 22:14') was parsed
from a typo in the frozen Mishneh Torah English translation itself
('[Leviticus 22:14]' where its own Hebrew reads ויקרא כה,יד and Sefer
HaMitzvos cites Leviticus 25:14). Only the derived pasuk_ref_en is
corrected to the accurate 'Leviticus 25:14'; the verbatim intro quote
keeps the source's typo, as a quote must.

Deterministic and rerunnable: reads v2 fresh, writes v3, and prints a
JSON before/after log of every changed field to stdout.
Approved by David 2026-11-30 ('do whatever is the accurate and
correct way').
"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
DATA = os.path.join(HERE, 'data')
ERRATA = 'step2-findings-2026-11-30'


def clean(s):
    s = re.sub(r'<[^>]+>', '', s or '')
    return re.sub(r'\s+', ' ', s).strip()


def load_versions(fname):
    d = json.load(open(os.path.join(SRC, fname)))
    return {v['language']: v['text'] for v in d['versions']}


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
    m = re.search(r'\(\s*' + HE_BOOKS + r'[\s,]+(' + HE_NUM + r')[\s,]+('
                  + HE_NUM + r')\s*\)', clean(text))
    if m:
        return (m.group(1), m.group(2).replace('"', ''),
                m.group(3).replace('"', ''))
    return None


def pasuk_he(mt_he):
    cit = he_citation(mt_he)
    return ' '.join(cit) if cit else None


mt_neg = load_versions('mishneh-torah-negative.json')
shm_pos = load_versions('sefer-hamitzvot-positive.json')
assert len(mt_neg['he']) == 370 and len(mt_neg['en']) == 370

# record id -> flat index of the topically matching frozen MT negative
# segment, plus Hebrew/English topic markers asserted in BOTH the
# segment and the record's (correct, untouched) Sefer HaMitzvos
# description.
SEGMENT_FIX = {
    'lo-saaseh-327': (327, 'ראשון של חג', 'first day of the Holiday'),
    'lo-saaseh-328': (328, 'שמיני של חג', 'eighth day of the Holiday'),
    'lo-saaseh-329': (326, 'הכיפורים', 'Yom Kippur'),
    'lo-saaseh-295': (295, 'בגלות רוצח בשגגה', 'unintentional killer'),
    'lo-saaseh-296': (294, 'כופר מן הרוצח', 'intentional murderer'),
}

data = json.load(open(os.path.join(DATA, 'mitzvot-canonical-v2.json')))
R = {r['id']: r for r in data['records']}
changes = []

for rid, (idx, he_mark, en_mark) in SEGMENT_FIX.items():
    rec = R[rid]
    seg_he, seg_en = mt_neg['he'][idx], mt_neg['en'][idx]
    # Topic assertions: the frozen segment must be about the same
    # mitzvah as the record's Sefer HaMitzvos description.
    assert he_mark in seg_he, f'{rid}: HE marker {he_mark!r} not in MT segment {idx}'
    assert en_mark in rec['description_en'], f'{rid}: record description mismatch'
    if rid == 'lo-saaseh-295':
        assert 'Exodus' not in seg_en and '35:32' in seg_en
    if rid == 'lo-saaseh-296':
        assert '35:31' in seg_en

    new = {
        'mishneh_torah_intro_he': clean(seg_he),
        'mishneh_torah_intro_en': clean(seg_en),
        'pasuk_ref_en': pasuk_en(clean(seg_en), rec['description_en']),
        'pasuk_ref_he': pasuk_he(seg_he),
    }
    entry = {'record': rid, 'source_segment': f'mishneh-torah-negative[{idx}]',
             'fields': {}}
    for field, val in new.items():
        if rec[field] != val:
            entry['fields'][field] = {'before': rec[field], 'after': val}
            rec[field] = val
    # evidence quote mirrors the intro field, as in the original build
    if rec['evidence']['mishneh_torah_intro_he'] != rec['mishneh_torah_intro_he']:
        entry['fields']['evidence.mishneh_torah_intro_he'] = {
            'before': rec['evidence']['mishneh_torah_intro_he'],
            'after': rec['mishneh_torah_intro_he']}
        rec['evidence']['mishneh_torah_intro_he'] = rec['mishneh_torah_intro_he']
    changed = ', '.join(entry['fields'])
    rec['flags'].append({
        'field': 'mishneh_torah_intro/pasuk_ref',
        'errata': ERRATA,
        'issue': ('Errata 2026-11-30 (step2/STEP2-REPORT.md §6): intro/pasuk '
                  'fields had been paired by list position and carried the '
                  f'neighbouring mitzvah\'s Mishneh Torah entry; reset from '
                  f'frozen mishneh-torah-negative segment {idx}. '
                  f'Changed: {changed}.')})
    entry['changed_fields'] = list(entry['fields'])
    changes.append(entry)

# ---- aseh-245: derived pasuk_ref_en corrected past the source's typo
rec = R['aseh-245']
assert rec['pasuk_ref_en'] == 'Leviticus 22:14', rec['pasuk_ref_en']
assert rec['pasuk_ref_he'] == 'ויקרא כה יד', rec['pasuk_ref_he']
_shm245 = shm_pos['en'][244]
_shm245 = _shm245 if isinstance(_shm245, str) else ' '.join(_shm245)
assert '(Leviticus 25:14)' in _shm245, 'SHM pos 245 must cite 25:14'
assert '[Leviticus 22:14]' in rec['mishneh_torah_intro_en'], \
    'frozen MT English typo expected verbatim in intro quote'
entry = {'record': 'aseh-245', 'source_segment': 'sefer-hamitzvot-positive[244]',
         'fields': {'pasuk_ref_en': {'before': rec['pasuk_ref_en'],
                                     'after': 'Leviticus 25:14'}},
         'changed_fields': ['pasuk_ref_en']}
rec['pasuk_ref_en'] = 'Leviticus 25:14'
rec['flags'].append({
    'field': 'pasuk_ref',
    'errata': ERRATA,
    'issue': ('Errata 2026-11-30 (step2/STEP2-REPORT.md §6): pasuk_ref_en '
              'corrected Leviticus 22:14 -> Leviticus 25:14. The 22:14 came '
              'from a typo in the frozen Mishneh Torah English translation '
              'itself; its Hebrew reads ויקרא כה,יד and Sefer HaMitzvos '
              'cites Leviticus 25:14. The verbatim intro quote keeps the '
              'source typo, as a quote must.')})
changes.append(entry)

data['meta'] = {**data['meta'],
                'version': 'v3 — Step 1 errata pass (Step 2 §6 findings) '
                           'applied 2026-11-30 (approved by David)',
                'derived_from': 'data/mitzvot-canonical-v2.json (preserved '
                                'unchanged); errata in step2/STEP2-REPORT.md '
                                '§6, applied by apply_errata.py'}

out = os.path.join(DATA, 'mitzvot-canonical-v3.json')
with open(out, 'w') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

print(json.dumps({'output': out, 'changes': changes},
                 ensure_ascii=False, indent=1))
