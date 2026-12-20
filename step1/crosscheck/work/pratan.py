import re, json, unicodedata

def clean(s):
    s = unicodedata.normalize('NFC', s or '')
    s = re.sub(r'[‎‏‪-‮⁦-⁩]', '', s)
    return s.strip()

def toks(s):
    s = clean(s)
    s = re.sub(r'["\'׳״.,;:!?()\[\]{}–—\-]', ' ', s)
    return [t for t in s.split() if len(t) > 1]

def dice(a, b):
    A, B = set(a), set(b)
    if not A or not B: return 0.0
    return 2 * len(A & B) / (len(A) + len(B))

lines = [l for l in open('work/mamre-chalukah.txt').read().split('\n')]
sefer_names = ['ספר המדע','ספר אהבה','ספר זמנים','ספר נשים','ספר קדושה','ספר הפלאה','ספר זרעים','ספר עבודה','ספר הקרבנות','ספר טהרה','ספר נזקים','ספר קניין','ספר משפטים','ספר שופטים']
sefer = 0
hilchos = []  # sefer, name, phrases
for l in lines:
    ls = l.strip()
    if ls in sefer_names:
        sefer = sefer_names.index(ls) + 1; continue
    m = re.match(r'^הלכות (.+?)\.\s*(.*)$', ls)
    if not m or sefer == 0: continue
    name, rest = m.group(1), m.group(2)
    if 'סידורן' in rest: continue
    phrases = []
    if 'מן המניין' in rest:
        phrases = []
    elif 'פרטן:' in rest:
        body = rest.split('פרטן:', 1)[1]
        parts = body.split(';')
        phrases = [re.sub(r'^\s*\([א-ת]{1,3}\)\s*', '', p).strip(' .') for p in parts]
        phrases = [p for p in phrases if p]
    elif re.search(r':\s*\(א\)', rest):
        body = re.split(r':\s*(?=\(א\))', rest, maxsplit=1)[1]
        parts = body.split(';')
        phrases = [re.sub(r'^\s*\([א-ת]{1,3}\)\s*', '', p).strip(' .') for p in parts]
        phrases = [p for p in phrases if p]
    else:
        sm = re.search(r'והי[אה] (.+)$', rest)
        if sm and ('מצות עשה אחת' in rest or 'מצות לא תעשה אחת' in rest):
            phrases = [sm.group(1).strip(' .')]
    hilchos.append({'sefer': sefer, 'name': name, 'phrases': phrases})

counts = json.load(open('work/mamre_hilchos_counts.json'))
print('hilchos:', len(hilchos))
bad = 0
for h, c in zip(hilchos, counts):
    assert h['name'] == c['name'], (h['name'], c['name'])
    if len(h['phrases']) != c['aseh'] + c['lo']:
        bad += 1
        print(f"PHRASE COUNT MISMATCH {h['name']}: phrases={len(h['phrases'])} counts={c['aseh']+c['lo']}")
print('phrase-count mismatches:', bad, '| total phrases:', sum(len(h['phrases']) for h in hilchos))
json.dump(hilchos, open('work/mamre_pratan.json', 'w'), ensure_ascii=False, indent=1)
