#!/usr/bin/env python3
"""Verify mitzvot-canonical-v4.json (v3 + alternate-numbering transparency
notes, approved by David 2026-12-11) and data/divergences.json against
the frozen sources.

Hard gates (any failure -> RESULT: FAIL, exit 1):
  a. All v1 evidence literal checks still pass on v2: every record's
     Sefer HaMitzvot Hebrew quote and Mishneh Torah list Hebrew quote
     occur literally in the frozen sources; every Sefaria link ref in
     evidence occurs in the frozen link graph.
  b. Counts: 248 aseh + 365 lo-saaseh = 613 records; numbers complete
     and unique per polarity; ids unique.
  c. Chinuch coverage: exactly 612 records carry a Chinuch siman;
     simanim 1-613 each held exactly once except 487 (held by none);
     lo-saaseh-148 is the only record without a Chinuch siman.
  d. Yad totals: all 14 per-sefer totals match the Rambam's Hakdamah
     totals (75,11,35,17,70,25,67,103,39,20,36,18,23,74), and
     per-hilchos counts (total and aseh/lo-saaseh split) match the
     Hakdamah enumeration as parsed in
     crosscheck/work/mamre_hilchos_counts.json (83 hilchos).
  e. divergences.json: both entries present and paired; the Chinuch 487
     Hebrew evidence quote occurs literally in the frozen Sefer
     HaChinukh source; the lo-saaseh-148 Hebrew evidence quote occurs
     literally in the frozen Sefer HaMitzvot (negative) source.
  f. Errata targeting (Step 2 §6, carried from v3): the five position-paired records
     (lo-saaseh-327/328/329/295/296) carry intro fields exactly equal
     to the cleaned frozen Mishneh Torah segment for their own
     mitzvah, with pasuk refs re-derived from that segment; aseh-245's
     pasuk_ref_en is 'Leviticus 25:14', occurring literally in the
     frozen Sefer HaMitzvos positive segment 245, while its verbatim
     intro quote still matches the frozen Mishneh Torah segment
     (source typo '[Leviticus 22:14]' and all).
  g. Alt-numbering notes: exactly aseh-17, aseh-18, lo-saaseh-148 and
     lo-saaseh-149 carry an alt_numbering_note, each with note text,
     canonical/alternate assignments and provenance; note text obeys
     the book-name convention (no English book names). Diff gate: v4
     differs from v3 only in those four records' added
     alt_numbering_note field and in meta version/derived_from.
Also reported: amendment-flag coverage (83 flags expected) and
errata-flag coverage (6 flags expected).
"""
import json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
SRC = os.path.join(STEP1, 'sources')
EXPECTED_SEFER_TOTALS = [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74]

# Dataset hilchos name (normalized Hebrew) -> Mamre Hakdamah name variants.
ALIAS = {
    'עבודה זרה': 'עבודה זרה וחוקות הגויים',
    'ערכין': 'ערכין וחרמין',
    'ביכורים': 'ביכורים עם שאר מתנות כהונה שבגבולין',
    'כלי המקדש': 'כלי המקדש והעובדים בו',
    'סנהדרין': 'סנהדרין והעונשין המסורין להם',
    'מלכים ומלחמותיהם': 'מלכים ומלחמות',
    'תעניות': 'תענייות',
    'מקוואות': 'מקוות',
    'טומאת אוכלים': 'טומאת אוכלין',
    'קריאת שמע': 'קרית שמע',
    'תפילה וברכת כהנים': 'תפילה וברכת כוהנים',
    'יום טוב': 'שביתת יום טוב',
    'יבום וחליצה': 'ייבום וחליצה',
    'כלאים': 'כלאיים',
    'איסורי המזבח': 'איסורי מזבח',
    'שאר אבות הטומאות': 'שאר אבות הטמאות',
    'מלוה ולווה': 'מלווה ולווה',
}

failures = []
notes = []


def text_corpus(fname):
    d = json.load(open(os.path.join(SRC, fname)))
    parts = []

    def walk(x):
        if isinstance(x, str):
            parts.append(x)
        elif isinstance(x, list):
            for i in x:
                walk(i)
        elif isinstance(x, dict):
            for i in x.values():
                walk(i)

    for v in d.get('versions', []):
        walk(v.get('text'))
    return '\n'.join(parts)


CORPORA = {
    ('aseh', 'shm'): text_corpus('sefer-hamitzvot-positive.json'),
    ('lo-saaseh', 'shm'): text_corpus('sefer-hamitzvot-negative.json'),
    ('aseh', 'mt'): text_corpus('mishneh-torah-positive.json'),
    ('lo-saaseh', 'mt'): text_corpus('mishneh-torah-negative.json'),
}
CHINUCH_CORPUS = text_corpus('sefer-hachinuch.json')
LINKS = json.load(open(os.path.join(SRC, 'sefer-hamitzvot-links.json')))
LINK_REFS = set()
for ls in LINKS.values():
    if isinstance(ls, list):
        for L in ls:
            LINK_REFS.add(L.get('ref', ''))

data = json.load(open(os.path.join(STEP1, 'data', 'mitzvot-canonical-v4.json')))
records = data['records']
R = {r['id']: r for r in records}

# --- (b) counts ----------------------------------------------------------------
aseh = [r for r in records if r['type'] == 'aseh']
lo = [r for r in records if r['type'] == 'lo-saaseh']
if len(records) != 613:
    failures.append(f'record count {len(records)} != 613')
if len(aseh) != 248:
    failures.append(f'aseh count {len(aseh)} != 248')
if len(lo) != 365:
    failures.append(f'lo-saaseh count {len(lo)} != 365')
if sorted(r['rambam_number'] for r in aseh) != list(range(1, 249)):
    failures.append('aseh numbers are not exactly 1-248')
if sorted(r['rambam_number'] for r in lo) != list(range(1, 366)):
    failures.append('lo-saaseh numbers are not exactly 1-365')
if len({r['id'] for r in records}) != 613:
    failures.append('record ids are not unique')

# --- (a) evidence literal checks -------------------------------------------------
ev_checked = ev_failed = 0
for r in records:
    for key, kind in [('sefer_hamitzvot_he', 'shm'), ('mishneh_torah_intro_he', 'mt')]:
        ev_checked += 1
        if r['evidence'][key] not in CORPORA[(r['type'], kind)]:
            ev_failed += 1
            if ev_failed <= 5:
                failures.append(f"evidence not found literally: {r['id']} {key}")
    for key in ('sefaria_link_mishneh_torah', 'sefaria_link_chinuch'):
        ref = r['evidence'].get(key)
        if ref:
            ev_checked += 1
            if ref not in LINK_REFS:
                ev_failed += 1
                failures.append(f'link ref not in frozen link graph: {r["id"]} {key}={ref}')
if ev_failed:
    failures.append(f'{ev_failed}/{ev_checked} evidence checks failed')

# --- (c) Chinuch coverage -----------------------------------------------------------
matched = [r for r in records if r['chinuch']]
held = Counter(r['chinuch']['number'] for r in matched)
if len(matched) != 612:
    failures.append(f'Chinuch coverage {len(matched)} != 612')
unheld = [n for n in range(1, 614) if held.get(n, 0) == 0]
if unheld != [487]:
    failures.append(f'unheld Chinuch simanim {unheld} != [487]')
dup = [n for n, c in held.items() if c > 1]
if dup:
    failures.append(f'Chinuch simanim held more than once: {dup}')
no_chinuch = [r['id'] for r in records if not r['chinuch']]
if no_chinuch != ['lo-saaseh-148']:
    failures.append(f'records without Chinuch {no_chinuch} != [lo-saaseh-148]')

# --- (d) Yad totals ------------------------------------------------------------------
totals = Counter(r['yad']['sefer_no'] for r in records)
actual = [totals.get(i, 0) for i in range(1, 15)]
if actual != EXPECTED_SEFER_TOTALS:
    failures.append(f'per-sefer totals {actual} != expected {EXPECTED_SEFER_TOTALS}')


def norm_hilchos(he):
    s = he.replace('\u2067', '').replace('\u2069', '').strip()
    if s.startswith('הלכות '):
        s = s[len('הלכות '):]
    return ALIAS.get(s, s)


mamre = json.load(open(os.path.join(STEP1, 'crosscheck', 'work',
                                    'mamre_hilchos_counts.json')))
ds_counts = {}
for r in records:
    key = (r['yad']['sefer_no'], norm_hilchos(r['yad']['hilchos_he']))
    a, l = ds_counts.get(key, (0, 0))
    ds_counts[key] = (a + (r['type'] == 'aseh'), l + (r['type'] == 'lo-saaseh'))
hilchos_bad = 0
for m in mamre:
    key = (m['sefer'], m['name'])
    got = ds_counts.get(key, (0, 0))
    if got != (m['aseh'], m['lo']):
        hilchos_bad += 1
        failures.append(f"hilchos {key}: dataset (aseh {got[0]}, lo {got[1]}) "
                        f"!= Hakdamah (aseh {m['aseh']}, lo {m['lo']})")
extra = [k for k in ds_counts if k not in {(m['sefer'], m['name']) for m in mamre}]
if extra:
    failures.append(f'dataset hilchos with no Hakdamah counterpart: {extra}')
notes.append(f'per-hilchos counts exact for {len(mamre) - hilchos_bad}/{len(mamre)} hilchos')

# --- (e) divergences.json --------------------------------------------------------------
div = json.load(open(os.path.join(STEP1, 'data', 'divergences.json')))
entries = {e['id']: e for e in div['divergences']}
if set(entries) != {'chinuch-487', 'lo-saaseh-148'}:
    failures.append(f'divergences entries {sorted(entries)} != the expected pair')
else:
    e487, e148 = entries['chinuch-487'], entries['lo-saaseh-148']
    if e487['chinuch']['number'] != 487 or e487['rambam_counterpart'] is not None:
        failures.append('chinuch-487 entry malformed')
    if e148['chinuch_counterpart'] is not None:
        failures.append('lo-saaseh-148 entry malformed')
    if e487['evidence']['sefer_hachinuch_he'] not in CHINUCH_CORPUS:
        failures.append('chinuch-487 evidence quote not found literally in '
                        'frozen Sefer HaChinukh source')
    if e148['evidence']['sefer_hamitzvot_he'] not in CORPORA[('lo-saaseh', 'shm')]:
        failures.append('lo-saaseh-148 evidence quote not found literally in '
                        'frozen Sefer HaMitzvot (negative) source')
    notes.append('divergences.json: both evidence quotes verified literally '
                 'in frozen sources')

# --- amendment flags (informational) ------------------------------------------------------
n_amend = sum(1 for r in records for f in r['flags']
              if f.get('amendment') == 'crosscheck-2026-11-30')
notes.append(f'cross-check amendment flags present: {n_amend} (expected 83)')
if n_amend != 83:
    failures.append(f'amendment flags {n_amend} != 83')

# --- (f) errata targeting ----------------------------------------------------------------------
import re as _re


def _clean(s):
    s = _re.sub(r'<[^>]+>', '', s or '')
    return _re.sub(r'\s+', ' ', s).strip()


def _versions(fname):
    d = json.load(open(os.path.join(SRC, fname)))
    return {v['language']: v['text'] for v in d['versions']}


_mt_neg = _versions('mishneh-torah-negative.json')
_mt_pos = _versions('mishneh-torah-positive.json')
_shm_pos = _versions('sefer-hamitzvot-positive.json')
SEGMENT_FIX = {'lo-saaseh-327': 327, 'lo-saaseh-328': 328,
               'lo-saaseh-329': 326, 'lo-saaseh-295': 295,
               'lo-saaseh-296': 294}
errata_checked = 0
for rid, idx in SEGMENT_FIX.items():
    r = R[rid]
    for field, lang in [('mishneh_torah_intro_he', 'he'),
                        ('mishneh_torah_intro_en', 'en')]:
        errata_checked += 1
        if r[field] != _clean(_mt_neg[lang][idx]):
            failures.append(f'{rid} {field} != cleaned frozen MT segment {idx}')
    errata_checked += 1
    if r['evidence']['mishneh_torah_intro_he'] != r['mishneh_torah_intro_he']:
        failures.append(f'{rid} evidence intro quote != intro field')
    exp_en = _re.search(r'\[([A-Z][A-Za-z ]+\d+:\d+[^\]]*)\]',
                        r['mishneh_torah_intro_en']).group(1).strip()
    errata_checked += 1
    if r['pasuk_ref_en'] != exp_en:
        failures.append(f"{rid} pasuk_ref_en {r['pasuk_ref_en']} != {exp_en} "
                        'from its own corrected intro')

r = R['aseh-245']
errata_checked += 1
if r['pasuk_ref_en'] != 'Leviticus 25:14':
    failures.append(f"aseh-245 pasuk_ref_en {r['pasuk_ref_en']} != Leviticus 25:14")
_seg245 = _shm_pos['en'][244]
_seg245 = _seg245 if isinstance(_seg245, str) else ' '.join(_seg245)
errata_checked += 1
if '(Leviticus 25:14)' not in _seg245:
    failures.append('aseh-245: (Leviticus 25:14) not in frozen SHM positive segment 245')
errata_checked += 1
if r['mishneh_torah_intro_en'] != _clean(_mt_pos['en'][244]):
    failures.append('aseh-245 intro_en no longer matches frozen MT segment verbatim')
errata_checked += 1
if r['mishneh_torah_intro_he'] != _clean(_mt_pos['he'][244]):
    failures.append('aseh-245 intro_he no longer matches frozen MT segment verbatim')
notes.append(f'errata targeted checks run: {errata_checked} '
             '(5 segment resets + aseh-245 pasuk)')

n_errata = sum(1 for rec in records for f in rec['flags']
               if f.get('errata') == 'step2-findings-2026-11-30')
notes.append(f'errata flags present: {n_errata} (expected 6)')
if n_errata != 6:
    failures.append(f'errata flags {n_errata} != 6')

# --- (g) alt-numbering notes + diff gate vs v3 ------------------------------------------
ALT_RECORDS = {'aseh-17', 'aseh-18', 'lo-saaseh-148', 'lo-saaseh-149'}
noted = {r['id'] for r in records if 'alt_numbering_note' in r}
if noted != ALT_RECORDS:
    failures.append(f'records with alt_numbering_note {sorted(noted)} '
                    f'!= {sorted(ALT_RECORDS)}')
EN_BOOKS = ['Genesis', 'Exodus', 'Leviticus', 'Numbers', 'Deuteronomy']
for rid in sorted(noted & ALT_RECORDS):
    obj = R[rid]['alt_numbering_note']
    for key in ('note', 'canonical_assignment', 'alternate_assignment',
                'provenance'):
        if key not in obj:
            failures.append(f'{rid} alt_numbering_note missing {key}')
    alt = obj.get('alternate_assignment', {})
    for key in ('system', 'this_mitzvah_number', 'paired_record',
                'paired_mitzvah_number'):
        if key not in alt:
            failures.append(f'{rid} alternate_assignment missing {key}')
    blob = json.dumps(obj, ensure_ascii=False)
    for b in EN_BOOKS:
        if b in blob:
            failures.append(f'{rid} alt_numbering_note uses English book '
                            f'name {b}')
    if 'EDITIONS-REPORT' not in obj.get('provenance', ''):
        failures.append(f'{rid} alt_numbering_note provenance does not '
                        'cite editions/EDITIONS-REPORT.md')
# Mirroring: paired records must point at each other with swapped numbers.
for a, b in [('aseh-17', 'aseh-18'), ('lo-saaseh-148', 'lo-saaseh-149')]:
    if a in noted and b in noted:
        aa = R[a]['alt_numbering_note']['alternate_assignment']
        bb = R[b]['alt_numbering_note']['alternate_assignment']
        if aa['paired_record'] != b or bb['paired_record'] != a:
            failures.append(f'{a}/{b} alt notes do not pair with each other')
        if aa['this_mitzvah_number'] != R[b]['rambam_number'] or \
           bb['this_mitzvah_number'] != R[a]['rambam_number']:
            failures.append(f'{a}/{b} alternate numbers are not the swap')
notes.append(f'alt_numbering_note present on: {sorted(noted)} (expected '
             'the 4 named records)')

_v3 = json.load(open(os.path.join(STEP1, 'data', 'mitzvot-canonical-v3.json')))
_V3 = {rec['id']: rec for rec in _v3['records']}
diff_bad = 0
for rec in records:
    old = _V3[rec['id']]
    if rec['id'] not in ALT_RECORDS:
        if rec != old:
            diff_bad += 1
            failures.append(f"v4 differs from v3 outside alt-note scope: {rec['id']}")
        continue
    stripped = {k: v for k, v in rec.items() if k != 'alt_numbering_note'}
    if stripped != old:
        diff_bad += 1
        failures.append(f"v4 changed {rec['id']} beyond the added "
                        'alt_numbering_note field')
meta_new = {k: v for k, v in data['meta'].items()
            if k not in ('version', 'derived_from')}
meta_old = {k: v for k, v in _v3['meta'].items()
            if k not in ('version', 'derived_from')}
if meta_new != meta_old:
    diff_bad += 1
    failures.append('v4 meta differs from v3 beyond version/derived_from')
if not data['meta'].get('version', '').startswith('v4'):
    failures.append('v4 meta version does not start with v4')
notes.append(f'diff gate vs v3: {"clean" if not diff_bad else "VIOLATED"} '
             '(only the 4 named records differ, only by the added '
             'alt_numbering_note; meta only version/derived_from)')

# --- report -----------------------------------------------------------------------------------
print('=== Kinyan Taryag Step 1 — v4 verification (v3 + alt-numbering notes) ===')
print(f'records: {len(records)} (aseh {len(aseh)}, lo-saaseh {len(lo)})')
print(f'evidence checks: {ev_checked}, failed: {ev_failed}')
print(f'Chinuch coverage: {len(matched)}/613; unheld simanim: {unheld}; '
      f'records without Chinuch: {no_chinuch}')
print(f'per-sefer totals: {actual}')
for n in notes:
    print('note:', n)
if failures:
    print(f'RESULT: FAIL ({len(failures)} problem(s))')
    for f in failures:
        print('  FAIL:', f)
    sys.exit(1)
print('RESULT: PASS')
