#!/usr/bin/env python3
"""Verify mitzvot-canonical.json against the frozen Sefaria sources.

Hard gates (any failure -> RESULT: FAIL, exit 1):
  1. Every record's evidence quotes occur LITERALLY in the frozen source
     they claim to come from: the Sefer HaMitzvot Hebrew segment, the
     Mishneh Torah list Hebrew segment, and — where present — the
     Sefaria link refs for the Mishneh Torah location and Chinuch siman
     (checked against the frozen link graph).
  2. Counts: 248 aseh + 365 lo-saaseh = 613 records; numbers complete
     and unique per polarity; ids unique.
  3. Yad placement coverage: every record carries sefer + hilchos and a
     derivation method.
  4. Chinuch consistency: matched Chinuch numbers unique; every record
     with chinuch=null carries a flag; every chinuch matched by
     'sefaria-link' has its link ref in evidence.
  5. Frozen Shorashim source holds exactly 14 sections.

Reported (not a hard gate — placement totals rest partly on flagged
fallback placements and on the inherited draft's counts):
  6. Per-sefer mitzvah totals vs the known structure totals
     (75,11,35,17,70,25,67,103,39,20,36,18,23,74 = 613), with every
     mismatching sefer listed.
"""
import json, os, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
STEP1 = os.path.dirname(HERE)
SRC = os.path.join(STEP1, 'sources')
EXPECTED_SEFER_TOTALS = [75, 11, 35, 17, 70, 25, 67, 103, 39, 20, 36, 18, 23, 74]

failures = []
warnings = []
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
LINKS = json.load(open(os.path.join(SRC, 'sefer-hamitzvot-links.json')))
LINK_REFS = set()
for ls in LINKS.values():
    if isinstance(ls, list):
        for L in ls:
            LINK_REFS.add(L.get('ref', ''))

data = json.load(open(os.path.join(STEP1, 'data', 'mitzvot-canonical.json')))
records = data['records']

# --- counts ------------------------------------------------------------------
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

# --- evidence quotes -----------------------------------------------------------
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

# --- Yad placement coverage ------------------------------------------------------
no_place = [r['id'] for r in records
            if not r.get('yad') or not r['yad'].get('sefer_en')
            or not r['yad'].get('hilchos_en') or not r['yad'].get('method')]
if no_place:
    failures.append(f'{len(no_place)} records lack Yad placement: {no_place[:5]}')
methods = Counter(r['yad']['method'] for r in records)
notes.append('Yad placement methods: ' + ', '.join(f'{k}={v}' for k, v in sorted(methods.items())))

# --- per-sefer totals (reported) ---------------------------------------------------
totals = Counter(r['yad']['sefer_no'] for r in records)
actual = [totals.get(i, 0) for i in range(1, 15)]
mismatch = [(i + 1, actual[i], EXPECTED_SEFER_TOTALS[i])
            for i in range(14) if actual[i] != EXPECTED_SEFER_TOTALS[i]]
if mismatch:
    for sefer, got, exp in mismatch:
        warnings.append(f'sefer {sefer}: {got} assigned vs {exp} expected')
notes.append(f'per-sefer totals exact for {14 - len(mismatch)}/14 sefarim')

# --- Chinuch consistency -------------------------------------------------------------
matched = [r for r in records if r['chinuch']]
chnos = [r['chinuch']['number'] for r in matched]
if len(chnos) != len(set(chnos)):
    failures.append('duplicate Chinuch numbers among matched records')
unflagged = [r['id'] for r in records
             if r['chinuch'] is None and not any(f['field'] == 'chinuch' for f in r['flags'])]
if unflagged:
    failures.append(f'{len(unflagged)} unmatched records carry no chinuch flag')
bad_link = [r['id'] for r in matched
            if r['chinuch']['method'] == 'sefaria-link'
            and not r['evidence'].get('sefaria_link_chinuch')]
if bad_link:
    failures.append(f'chinuch link-matched records missing link evidence: {bad_link[:5]}')
by_method = Counter(r['chinuch']['method'] for r in matched)
notes.append(f"Chinuch coverage: {len(matched)}/613 ({len(matched) / 6.13:.1f}%) — "
             + ', '.join(f'{k}={v}' for k, v in sorted(by_method.items()))
             + f'; {613 - len(matched)} flagged unmatched')

# --- Shorashim -------------------------------------------------------------------------
sho = json.load(open(os.path.join(SRC, 'sefer-hamitzvot-shorashim.json')))
if len(sho['versions'][0]['text']) != 14:
    failures.append('Shorashim frozen source does not hold 14 sections')

# --- pasuk coverage (informational) -------------------------------------------------------
with_pasuk = sum(1 for r in records if r['pasuk_ref_en'])
notes.append(f'pasuk citation (English) present for {with_pasuk}/613 records; '
             f"(Hebrew) for {sum(1 for r in records if r['pasuk_ref_he'])}/613")

# --- report ---------------------------------------------------------------------------------
print('=== Kinyan Taryag Step 1 — dataset verification ===')
print(f'records: {len(records)} (aseh {len(aseh)}, lo-saaseh {len(lo)})')
print(f'evidence checks: {ev_checked}, failed: {ev_failed}')
print(f'Yad placement coverage: {613 - len(no_place)}/613')
print(f'per-sefer totals: {actual} (sum {sum(actual)})')
for n in notes:
    print('note:', n)
for w in warnings:
    print('WARNING (totals):', w)
if failures:
    print(f'RESULT: FAIL ({len(failures)} problem(s))')
    for f in failures:
        print('  FAIL:', f)
    sys.exit(1)
print('RESULT: PASS' + (' (with totals warnings above)' if warnings else ''))
