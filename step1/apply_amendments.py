#!/usr/bin/env python3
"""Apply the Step 1 cross-check amendments (CROSSCHECK.md) to the canonical
dataset, producing data/mitzvot-canonical-v2.json + data/divergences.json.

David approved all 83 amendments on 2026-11-30. The original
data/mitzvot-canonical.json is read-only here and is never written.

Amendment inventory (every item traceable to a CROSSCHECK.md table row):
  A. §1 — 51 Chinuch additions (matcher misses; HaMichlol concordance).
  B. §2 — 20 Chinuch corrections: 19 reassignments + 1 removal
     (lo-saaseh-148's false Chinuch 215; genuine difference, §3).
  C. §5 — 12 Yad placement moves (Mechon Mamre Hakdamah enumeration).

Each amended record gains a flag:
  {'field': ..., 'amendment': 'crosscheck-2026-11-30', 'witness': ...,
   'issue': 'Cross-check amendment 2026-11-30 (CROSSCHECK.md §N): ...'}
Stale derivation flags superseded by an amendment (the 'no Chinuch match'
flag on §1 records; placement-derivation flags on §5 records) are removed.

Preconditions are asserted per item (the record's current value must equal
the "now" value CROSSCHECK.md documents). A failed precondition aborts
that item and is reported as a conflict — never improvised around.

Rerunnable: always rebuilds v2 from the untouched original.
"""
import json, os, re, sys
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'sources')
DATA = os.path.join(HERE, 'data')
AMENDMENT = 'crosscheck-2026-11-30'

# ---------------------------------------------------------------- A. §1 additions
ADDITIONS = {
    'aseh-120': 216, 'aseh-123': 220, 'aseh-127': 395, 'aseh-135': 112,
    'aseh-152': 155, 'aseh-154': 85, 'aseh-159': 297, 'aseh-160': 300,
    'aseh-164': 313, 'aseh-165': 317, 'aseh-167': 321, 'aseh-168': 325,
    'aseh-180': 524, 'aseh-190': 527, 'aseh-195': 479, 'aseh-212': 1,
    'aseh-215': 2, 'aseh-222': 579, 'aseh-227': 47, 'aseh-239': 54,
    'aseh-245': 336,
    'lo-saaseh-1': 26, 'lo-saaseh-2': 27, 'lo-saaseh-35': 512,
    'lo-saaseh-36': 513, 'lo-saaseh-37': 514, 'lo-saaseh-43': 251,
    'lo-saaseh-60': 70, 'lo-saaseh-62': 30, 'lo-saaseh-67': 391,
    'lo-saaseh-85': 110, 'lo-saaseh-87': 100, 'lo-saaseh-90': 186,
    'lo-saaseh-110': 358, 'lo-saaseh-120': 142, 'lo-saaseh-131': 215,
    'lo-saaseh-135': 282, 'lo-saaseh-136': 279, 'lo-saaseh-184': 148,
    'lo-saaseh-194': 111, 'lo-saaseh-211': 219, 'lo-saaseh-247': 228,
    'lo-saaseh-270': 540, 'lo-saaseh-312': 496, 'lo-saaseh-316': 71,
    'lo-saaseh-320': 32, 'lo-saaseh-323': 298, 'lo-saaseh-327': 319,
    'lo-saaseh-329': 315, 'lo-saaseh-336': 195, 'lo-saaseh-348': 210,
}

# ------------------------------------------------------- B. §2 corrections
# record -> (documented current siman, proposed siman or None = removal)
CORRECTIONS = {
    'aseh-149': (155, 153), 'aseh-162': (297, 308), 'aseh-141': (477, 475),
    'lo-saaseh-230': (475, 477), 'lo-saaseh-129': (145, 167),
    'lo-saaseh-130': (142, 145), 'lo-saaseh-167': (271, 270),
    'lo-saaseh-168': (270, 271), 'lo-saaseh-169': (505, 504),
    'lo-saaseh-170': (504, 505), 'lo-saaseh-189': (323, 303),
    'lo-saaseh-191': (303, 305), 'lo-saaseh-198': (282, 12),
    'lo-saaseh-304': (219, 241), 'lo-saaseh-315': (71, 69),
    'lo-saaseh-328': (319, 323), 'lo-saaseh-332': (196, 192),
    'lo-saaseh-333': (192, 196), 'lo-saaseh-347': (210, 35),
    'lo-saaseh-148': (215, None),
}

# ------------------------------------------------------- C. §5 placement moves
# record -> (documented current hilchos_en, target hilchos_en)
MOVES = {
    'aseh-248': ('Hilchos Nedarim', 'Hilchos Nachalos'),
    'lo-saaseh-303': ("Hilchos Chovel u'Mazik", "Hilchos De'os"),
    'lo-saaseh-157': ('Hilchos Shevuos', 'Hilchos Nedarim'),
    'aseh-23': ('Hilchos Beis HaBechirah', "Hilchos K'lei HaMikdash"),
    'aseh-181': ("Hilchos K'lei HaMikdash", "Hilchos Rotzeach u'Shmiras Nefesh"),
    'aseh-195': ("Hilchos Rotzeach u'Shmiras Nefesh", 'Hilchos Matnos Aniyim'),
    'aseh-114': ('Hilchos Matnos Aniyim', 'Hilchos Erachin'),
    'aseh-27': ('Hilchos Erachin', "Hilchos Temidin u'Musafin"),
    'aseh-90': ("Hilchos Temidin u'Musafin", 'Hilchos Pesulei HaMukdashin'),
    'aseh-94': ('Hilchos Pesulei HaMukdashin', 'Hilchos Nedarim'),
    'lo-saaseh-262': ('Hilchos Nedarim', 'Hilchos Ishus'),
    'lo-saaseh-346': ('Hilchos Ishus', 'Hilchos Issurei Biah'),
}
# Nachalos has no donor record in v1 (aseh-248 was its only member, misplaced).
NACHALOS = {'sefer_no': 13, 'sefer_en': 'Sefer Mishpatim',
            'sefer_he': '\u2067ספר משפטים\u2069',
            'hilchos_en': 'Hilchos Nachalos', 'hilchos_he': '\u2067הלכות נחלות\u2069'}


def clean(s):
    s = re.sub(r'<[^>]+>', '', s or '')
    return re.sub(r'\s+', ' ', s).strip()


def chinuch_title(seg0):
    m = re.search(r'<b>(.*?)</b>', seg0 or '')
    return clean(m.group(1)) if m else None


def load_chinuch_info():
    d = json.load(open(os.path.join(SRC, 'sefer-hachinuch.json')))
    vers = {v['language']: v['text'] for v in d['versions']}
    info = {}
    for i in range(613):
        info[i + 1] = {
            'title_he': chinuch_title(vers['he'][i][0]),
            'title_en': chinuch_title(vers['en'][i][0]),
            'seg0_he_raw': vers['he'][i][0],
            'description_he': clean(vers['he'][i][0]),
            'description_en': clean(vers['en'][i][0]),
        }
    return info


def main():
    conflicts = []
    data = json.load(open(os.path.join(DATA, 'mitzvot-canonical.json')))
    records = data['records']
    R = {r['id']: r for r in records}
    chinfo = load_chinuch_info()
    removed_top_flags = set()  # (record, issue) pairs dropped from top-level flags

    def drop_record_flags(rec, field, pred):
        kept = []
        for f in rec['flags']:
            if f.get('field') == field and pred(f.get('issue', '')):
                removed_top_flags.add((rec['id'], f['issue']))
            else:
                kept.append(f)
        rec['flags'] = kept

    def add_flag(rec, field, witness, issue):
        rec['flags'].append({'field': field, 'amendment': AMENDMENT,
                             'witness': witness, 'issue': issue})

    def set_chinuch(rec, number):
        c = chinfo[number]
        rec['chinuch'] = {'number': number, 'title_he': c['title_he'],
                          'title_en': c['title_en'],
                          'method': 'crosscheck-concordance'}

    # ---- A. additions
    n_add = 0
    for rid, siman in ADDITIONS.items():
        r = R[rid]
        if r['chinuch'] is not None:
            conflicts.append(f'A {rid}: expected chinuch=None, found '
                             f"{r['chinuch']['number']} — NOT applied")
            continue
        drop_record_flags(r, 'chinuch',
                          lambda s: s.startswith('no Chinuch link in Sefaria'))
        set_chinuch(r, siman)
        add_flag(r, 'chinuch', 'HaMichlol concordance (CROSSCHECK.md §1)',
                 f'Cross-check amendment 2026-11-30 (CROSSCHECK.md §1): '
                 f'Chinuch {siman} assigned — Step 1 matcher miss; '
                 f'concordance evidence quoted in CROSSCHECK.md §1.')
        n_add += 1

    # ---- B. corrections
    n_corr = 0
    for rid, (now, new) in CORRECTIONS.items():
        r = R[rid]
        cur = r['chinuch']['number'] if r['chinuch'] else None
        if cur != now:
            conflicts.append(f'B {rid}: expected current Chinuch {now}, '
                             f'found {cur} — NOT applied')
            continue
        if new is None:
            r['chinuch'] = None
            add_flag(r, 'chinuch', 'OU Torah Taryag + HaMichlol (CROSSCHECK.md §3)',
                     'Cross-check amendment 2026-11-30 (CROSSCHECK.md §2/§3): '
                     'false Chinuch 215 removed — genuine counting difference: '
                     'the Chinuch omits this mitzvah (see data/divergences.json).')
        else:
            set_chinuch(r, new)
            add_flag(r, 'chinuch', 'HaMichlol concordance (CROSSCHECK.md §2)',
                     f'Cross-check amendment 2026-11-30 (CROSSCHECK.md §2): '
                     f'Chinuch corrected {now} → {new}; concordance evidence '
                     f'quoted in CROSSCHECK.md §2.')
        n_corr += 1

    # ---- C. placement moves
    donors = {}
    for r in records:
        y = r['yad']
        donors.setdefault(y['hilchos_en'], {'sefer_no': y['sefer_no'],
                                            'sefer_en': y['sefer_en'],
                                            'sefer_he': y['sefer_he'],
                                            'hilchos_en': y['hilchos_en'],
                                            'hilchos_he': y['hilchos_he']})
    donors['Hilchos Nachalos'] = NACHALOS
    n_move = 0
    for rid, (now_h, target_h) in MOVES.items():
        r = R[rid]
        if r['yad']['hilchos_en'] != now_h:
            conflicts.append(f'C {rid}: expected current placement {now_h}, '
                             f"found {r['yad']['hilchos_en']} — NOT applied")
            continue
        old = f"{r['yad']['sefer_en']} / {now_h}"
        drop_record_flags(r, 'yad', lambda s: True)
        d = donors[target_h]
        r['yad'] = {**d, 'link_ref': r['yad'].get('link_ref'),
                    'method': 'crosscheck-hakdamah'}
        add_flag(r, 'yad', 'Mechon Mamre Hakdamah (CROSSCHECK.md §5)',
                 f'Cross-check amendment 2026-11-30 (CROSSCHECK.md §5): '
                 f'placement changed from {old} to {d["sefer_en"]} / '
                 f'{target_h} per the Rambam\'s Hakdamah enumeration '
                 f'(Mechon Mamre).')
        n_move += 1

    # ---- top-level flags: drop entries mirroring removed record flags
    if removed_top_flags:
        data['flags'] = [f for f in data['flags']
                         if (f.get('record'), f.get('issue'))
                         not in removed_top_flags]

    # ---- meta
    totals = Counter(r['yad']['sefer_no'] for r in records)
    data['meta'] = {**data['meta'],
                    'version': 'v2 — 83 cross-check amendments applied '
                               '2026-11-30 (approved by David)',
                    'derived_from': 'data/mitzvot-canonical.json (preserved '
                                    'unchanged); amendments in '
                                    'crosscheck/CROSSCHECK.md, applied by '
                                    'apply_amendments.py',
                    'chinuch_matched': sum(1 for r in records if r['chinuch']),
                    'per_sefer_totals': [totals.get(i, 0) for i in range(1, 15)]}

    out = os.path.join(DATA, 'mitzvot-canonical-v2.json')
    with open(out, 'w') as f:
        json.dump(data, f, ensure_ascii=False, indent=1)

    # ---- divergences.json (the one genuine counting difference, §3)
    lo148 = R['lo-saaseh-148']
    c487 = chinfo[487]
    divergences = {
        'meta': {
            'project': 'Kinyan Taryag — genuine counting divergences',
            'built': '2026-11-30',
            'note': 'Structured seed for the List orphan lines and the '
                    'Matrix empty cells (David\'s decision, 2026-11-30). '
                    'Source: CROSSCHECK.md §3; texts from frozen sources '
                    'in step1/sources/.',
        },
        'divergences': [
            {
                'id': 'chinuch-487',
                'kind': 'counted_by_chinuch_not_rambam',
                'chinuch': {
                    'number': 487,
                    'title_he': c487['title_he'],
                    'title_en': c487['title_en'],
                    'description_he': c487['description_he'],
                    'description_en': c487['description_en'],
                    'pasuk_ref_en': 'Deuteronomy 16:5',
                    'pasuk_ref_he': 'דברים טז ה',
                },
                'rambam_counterpart': None,
                'paired_divergence': 'lo-saaseh-148',
                'evidence': {'sefer_hachinuch_he': c487['seg0_he_raw']},
                'witnesses': [
                    'OU Torah, Taryag on Chinuch 487: "This mitzvah is '
                    'exceptional in that it is the only one in the Sefer '
                    'HaChinuch that is not in the Rambam\'s Sefer '
                    'HaMitzvos… he appears to have based this mitzvah on '
                    'an earlier draft of the Rambam\'s Sefer HaMitzvos. '
                    'In any event, the Rambam removed this mitzvah from '
                    'his revised list and replaced it with his negative '
                    'mitzvah #149, a prohibition against non-kohanim '
                    'eating certain sacrifices based on Exodus 29:33."',
                    'HaMichlol, introduction: "חידוש נוסף הוא הוספת מצווה '
                    'תפ״ז לפי מניין החינוך: איסור הקרבת הפסח בבמת יחיד '
                    'בזמן היתר במות. במקומה החסיר החינוך את איסור אכילת '
                    'קדשי קדשים לזר" (CROSSCHECK.md §3).',
                ],
            },
            {
                'id': 'lo-saaseh-148',
                'kind': 'counted_by_rambam_not_chinuch',
                'rambam': {
                    'type': 'lo-saaseh',
                    'number': 148,
                    'description_he': lo148['description_he'],
                    'description_en': lo148['description_en'],
                    'mishneh_torah_intro_he': lo148['mishneh_torah_intro_he'],
                    'pasuk_ref_en': lo148['pasuk_ref_en'],
                    'pasuk_ref_he': lo148['pasuk_ref_he'],
                },
                'chinuch_counterpart': None,
                'paired_divergence': 'chinuch-487',
                'evidence': {
                    'sefer_hamitzvot_he':
                        lo148['evidence']['sefer_hamitzvot_he'].strip(),
                },
                'numbering_note': 'OU Torah and HaMichlol call this mitzvah '
                                  'negative #149 (לאו קמ״ט); in the '
                                  'dataset\'s numbering (Warsaw Sefer '
                                  'HaMitzvos, agreeing with Mechon Mamre\'s '
                                  'Hakdamah) it is 148 and bikkurim is 149. '
                                  'Topic identity is unambiguous '
                                  '(CROSSCHECK.md §3).',
                'witnesses': [
                    'HaMichlol, introduction: "במקומה החסיר החינוך את '
                    'איסור אכילת קדשי קדשים לזר, המופיע כלאו קמ״ט במניין '
                    'המצוות של הרמב״ם" (CROSSCHECK.md §3).',
                ],
            },
        ],
    }
    with open(os.path.join(DATA, 'divergences.json'), 'w') as f:
        json.dump(divergences, f, ensure_ascii=False, indent=1)

    # ---- post-state summary (assertions live in qa/verify_v2.py)
    matched = [r for r in records if r['chinuch']]
    held = Counter(r['chinuch']['number'] for r in matched)
    print(f'applied: {n_add} additions, {n_corr} corrections, '
          f'{n_move} placement moves (total {n_add + n_corr + n_move})')
    print(f'chinuch coverage: {len(matched)}/613; unheld simanim: '
          f'{[n for n in range(1, 614) if held.get(n, 0) == 0]}; '
          f'duplicated: {[n for n, c in held.items() if c > 1]}')
    print(f'records without Chinuch: '
          f'{[r["id"] for r in records if not r["chinuch"]]}')
    print(f'per-sefer totals: {[totals.get(i, 0) for i in range(1, 15)]}')
    if conflicts:
        print(f'CONFLICTS ({len(conflicts)}) — items NOT applied:')
        for c in conflicts:
            print('  CONFLICT:', c)
        sys.exit(2)
    print('no conflicts; wrote', out, 'and data/divergences.json')


if __name__ == '__main__':
    main()
