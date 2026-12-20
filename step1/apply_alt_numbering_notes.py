#!/usr/bin/env python3
"""Step 1 alt-numbering transparency notes: build
data/mitzvot-canonical-v4.json from data/mitzvot-canonical-v3.json
(preserved unchanged).

Approved by David 2026-12-11: keep the canonical numbering exactly as
in v3 (the Sefer HaMitzvos body numbering, which every modern edition
of Sefer HaMitzvos prints) and add a transparency note to the four
records whose numbering differs elsewhere, so the historical
publication picture is on record without juggling two datasets.

Findings base: editions/EDITIONS-REPORT.md (2026-12-11), evidence
frozen in editions/sources/. Note wording below is drawn strictly
from that report.

  * aseh-17/18 (the two Sefer Torah mitzvos): not an edition variant.
    The Rambam himself ordered the pair king-first in Sefer HaMitzvos
    (17 = king, Devarim 17:18; 18 = every man, Devarim 31:19) and
    every-man-first in the short count at the head of Mishneh Torah
    (17 = every man, 18 = king). Both orders are still published
    today: all modern Sefer HaMitzvos editions (Kapach, Frankel,
    Bell/Chabad, Sefaria) print 17 = king, as this dataset does; all
    Mishneh Torah Hakdamah lists print 17 = every man. These two
    records straddle the lists: their Sefer HaMitzvos description
    fields follow the body order, while their mishneh_torah_intro
    fields (and the pasuk_ref derived from them) follow the Hakdamah
    order.
  * lo-saaseh-148/149: every Sefer HaMitzvos edition and Hakdamah
    list checked agrees with this dataset (148 = zar eating kodshei
    kodashim, Shemos 29:33; 149 = kohen eating bikkurim before
    placement, Devarim 12:17). The reversed numerals (148 = bikkurim,
    149 = zar) survive only in the OU Taryag and HaMichlol
    concordances and in some editions of the Chabad daily-study
    schedule; Chabad.org carries a standing warning about the swap.

Only change vs v3: an `alt_numbering_note` object added to exactly
these four records, plus version metadata. Deterministic and
rerunnable: reads v3 fresh, writes v4, prints a JSON log.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, 'data')
PROVENANCE = ('editions/EDITIONS-REPORT.md (2026-12-11); evidence '
              'frozen in editions/sources/')

ASEH_NOTE_17 = (
    'Alternate numbering: in the Rambam\'s own short count at the head '
    'of Mishneh Torah (the Hakdamah list), this pair is reversed — '
    'Aseh 17 is every man writing a Sefer Torah for himself (Devarim '
    '31:19) and Aseh 18 is the king (Devarim 17:18), so this mitzvah '
    '(the king) is #18 there. This is not an edition variant: the '
    'Rambam ordered the pair king-first in Sefer HaMitzvos and '
    'every-man-first in the Mishneh Torah short count, and both '
    'orders are still published today. All modern Sefer HaMitzvos '
    'editions (Kapach, Frankel, Bell/Chabad, Sefaria) print 17 = '
    'king, as this dataset does; all Mishneh Torah Hakdamah lists '
    'print 17 = every man. Note that this record straddles the two '
    'lists: its Sefer HaMitzvos description fields follow the body '
    'order (17 = king), while its mishneh_torah_intro fields — and '
    'the pasuk_ref derived from them — follow the Hakdamah order, '
    'so they state the every-man mitzvah.'
)
ASEH_NOTE_18 = (
    'Alternate numbering: in the Rambam\'s own short count at the head '
    'of Mishneh Torah (the Hakdamah list), this pair is reversed — '
    'Aseh 17 is every man writing a Sefer Torah for himself (Devarim '
    '31:19) and Aseh 18 is the king (Devarim 17:18), so this mitzvah '
    '(every man) is #17 there. This is not an edition variant: the '
    'Rambam ordered the pair king-first in Sefer HaMitzvos and '
    'every-man-first in the Mishneh Torah short count, and both '
    'orders are still published today. All modern Sefer HaMitzvos '
    'editions (Kapach, Frankel, Bell/Chabad, Sefaria) print 17 = '
    'king and 18 = every man, as this dataset does; all Mishneh '
    'Torah Hakdamah lists print 17 = every man. Note that this '
    'record straddles the two lists: its Sefer HaMitzvos description '
    'fields follow the body order (18 = every man), while its '
    'mishneh_torah_intro fields — and the pasuk_ref derived from '
    'them — follow the Hakdamah order, so they state the king '
    'mitzvah.'
)
LO_NOTE_148 = (
    'Alternate numbering: the OU Taryag and HaMichlol concordances '
    'reverse this pair (Lo Saaseh 148 = kohen eating bikkurim before '
    'placement, Devarim 12:17; 149 = zar eating kodshei kodashim, '
    'Shemos 29:33), so this mitzvah (zar) is #149 there; the '
    'reversal also appears in some editions of the Chabad '
    'daily-study schedule, and Chabad.org carries a standing '
    'warning about the swap. Every Sefer HaMitzvos edition and '
    'every Mishneh Torah Hakdamah list checked agrees with the '
    'numbering used here (148 = zar, 149 = bikkurim); the reversed '
    'numerals survive only in that reference layer, not in modern '
    'printed editions of Sefer HaMitzvos itself.'
)
LO_NOTE_149 = (
    'Alternate numbering: the OU Taryag and HaMichlol concordances '
    'reverse this pair (Lo Saaseh 148 = kohen eating bikkurim before '
    'placement, Devarim 12:17; 149 = zar eating kodshei kodashim, '
    'Shemos 29:33), so this mitzvah (bikkurim) is #148 there; the '
    'reversal also appears in some editions of the Chabad '
    'daily-study schedule, and Chabad.org carries a standing '
    'warning about the swap. Every Sefer HaMitzvos edition and '
    'every Mishneh Torah Hakdamah list checked agrees with the '
    'numbering used here (148 = zar, 149 = bikkurim); the reversed '
    'numerals survive only in that reference layer, not in modern '
    'printed editions of Sefer HaMitzvos itself.'
)

NOTES = {
    'aseh-17': {
        'note': ASEH_NOTE_17,
        'canonical_assignment': 'Aseh 17 = the king writes a Sefer Torah '
                                'for himself (Devarim 17:18); Aseh 18 = '
                                'every man (Devarim 31:19) — Sefer '
                                'HaMitzvos body order',
        'alternate_assignment': {
            'system': 'Mishneh Torah Hakdamah short count (the '
                      'Rambam\'s own second list)',
            'this_mitzvah_number': 18,
            'paired_record': 'aseh-18',
            'paired_mitzvah_number': 17,
        },
        'provenance': PROVENANCE,
    },
    'aseh-18': {
        'note': ASEH_NOTE_18,
        'canonical_assignment': 'Aseh 17 = the king writes a Sefer Torah '
                                'for himself (Devarim 17:18); Aseh 18 = '
                                'every man (Devarim 31:19) — Sefer '
                                'HaMitzvos body order',
        'alternate_assignment': {
            'system': 'Mishneh Torah Hakdamah short count (the '
                      'Rambam\'s own second list)',
            'this_mitzvah_number': 17,
            'paired_record': 'aseh-17',
            'paired_mitzvah_number': 18,
        },
        'provenance': PROVENANCE,
    },
    'lo-saaseh-148': {
        'note': LO_NOTE_148,
        'canonical_assignment': 'Lo Saaseh 148 = zar (non-kohen) eating '
                                'kodshei kodashim (Shemos 29:33); Lo '
                                'Saaseh 149 = kohen eating bikkurim '
                                'before placement (Devarim 12:17)',
        'alternate_assignment': {
            'system': 'OU Taryag and HaMichlol concordances (and some '
                      'Chabad daily-study schedule editions)',
            'this_mitzvah_number': 149,
            'paired_record': 'lo-saaseh-149',
            'paired_mitzvah_number': 148,
        },
        'provenance': PROVENANCE,
    },
    'lo-saaseh-149': {
        'note': LO_NOTE_149,
        'canonical_assignment': 'Lo Saaseh 148 = zar (non-kohen) eating '
                                'kodshei kodashim (Shemos 29:33); Lo '
                                'Saaseh 149 = kohen eating bikkurim '
                                'before placement (Devarim 12:17)',
        'alternate_assignment': {
            'system': 'OU Taryag and HaMichlol concordances (and some '
                      'Chabad daily-study schedule editions)',
            'this_mitzvah_number': 148,
            'paired_record': 'lo-saaseh-148',
            'paired_mitzvah_number': 149,
        },
        'provenance': PROVENANCE,
    },
}

# Identity assertions: each target record must be the mitzvah the note
# describes, checked against its Sefer HaMitzvos description.
IDENTITY = {
    'aseh-17': 'king',
    'aseh-18': 'every man',
    'lo-saaseh-148': 'outsider not eat higher consecrated',
    'lo-saaseh-149': 'priests from eating firstfruits',
}

data = json.load(open(os.path.join(DATA, 'mitzvot-canonical-v3.json')))
R = {r['id']: r for r in data['records']}
assert len(data['records']) == 613
changes = []

for rid, note_obj in NOTES.items():
    rec = R[rid]
    assert IDENTITY[rid] in rec['description_en'], \
        f'{rid}: description does not match expected mitzvah'
    assert 'alt_numbering_note' not in rec, f'{rid}: note already present'
    rec['alt_numbering_note'] = note_obj
    changes.append({'record': rid, 'added_field': 'alt_numbering_note',
                    'note': note_obj['note']})

data['meta'] = {**data['meta'],
                'version': 'v4 — alternate-numbering transparency notes '
                           'added 2026-12-11 (approved by David); '
                           'canonical numbering unchanged from v3',
                'derived_from': 'data/mitzvot-canonical-v3.json (preserved '
                                'unchanged); findings in '
                                'editions/EDITIONS-REPORT.md, applied by '
                                'apply_alt_numbering_notes.py'}

out = os.path.join(DATA, 'mitzvot-canonical-v4.json')
with open(out, 'w') as f:
    json.dump(data, f, ensure_ascii=False, indent=1)

print(json.dumps({'output': out, 'changes': changes},
                 ensure_ascii=False, indent=1))
