import re, json, unicodedata

def clean(s):
    s = unicodedata.normalize('NFC', s or '')
    s = re.sub(r'[‎‏‪-‮⁦-⁩]', '', s)
    return s.strip()

def toks(s):
    s = clean(s)
    s = re.sub(r'["\'\'׳״.,;:!?()\[\]{}–—-]', ' ', s)
    return [t for t in s.split() if len(t) > 1]

def dice(a, b):
    A, B = set(a), set(b)
    if not A or not B: return 0.0
    return 2*len(A & B) / (len(A) + len(B))

# ---- parse Mamre chalukah into (sefer_idx, hilchos_name, [phrases]) ----
lines = [l for l in open('work/mamre-chalukah.txt').read().split('\n')]
sefer_names = ['ספר המדע','ספר אהבה','ספר זמנים','ספר נשים','ספר קדושה','ספר הפלאה','ספר זרעים','ספר עבודה','ספר הקרבנות','ספר טהרה','ספר נזקים','ספר קניין','ספר משפטים','ספר שופטים']
sefer = 0
hilchos_list = []  # (sefer_no, name, [phrases])
for l in lines:
    ls = l.strip()
    if ls in sefer_names:
        sefer = sefer_names.index(ls) + 1
        continue
    m = re.match(r'^הלכות (.+?)\.\s*(.*)$', ls)
    if m and sefer > 0:
        name, rest = m.group(1), m.group(2)
        if 'סידורן' in rest or rest.startswith('יש בכללן') is False and 'פרטן' not in rest and 'מצות' not in rest[:12]:
            pass
        phrases = []
        pm = re.search(r'פרטן:(.*)$', rest)
        if pm:
            body = pm.group(1)
            parts = re.split(r'\([א-ת]+\)', body)
            phrases = [p.strip(' ;.') for p in parts if p.strip(' ;.')]
        else:
            sm = re.search(r'(?:מצות עשה אחת|מצות לא תעשה אחת|שתי מצוות[^;]*), והי[אה] (.*)$', rest)
            if sm: phrases = [sm.group(1).strip(' .')]
            else:
                sm2 = re.search(r'והיא (.*)$', rest)
                if sm2: phrases = [sm2.group(1).strip(' .')]
        if phrases:
            hilchos_list.append((sefer, name, phrases))

print('hilchos parsed:', len(hilchos_list), '| total phrases:', sum(len(p) for _,_,p in hilchos_list))
json.dump([{'sefer': s, 'name': n, 'phrases': p} for s, n, p in hilchos_list],
          open('work/mamre_hilchos.json', 'w'), ensure_ascii=False, indent=1)

# ---- load dataset ----
d = json.load(open('../data/mitzvot-canonical.json'))
recs = d['records']

# canonical index for dataset hilchos: match dataset hilchos_he to mamre names by token overlap
mamre_names = [n for _, n, _ in hilchos_list]
def canon_idx(hilchos_he):
    h = clean(hilchos_he).replace('הלכות', '').strip()
    best, bi = 0, -1
    for i, n in enumerate(mamre_names):
        sc = dice(toks(h), toks(n))
        if sc > best: best, bi = sc, i
    return bi if best >= 0.5 else -1

# phrase index
phrase_entries = []  # (hilchos_idx, phrase)
for i, (s, n, ps) in enumerate(hilchos_list):
    for p in ps:
        phrase_entries.append((i, p))

results = {}
for r in recs:
    intro = toks(r.get('mishneh_torah_intro_he', ''))
    best, bi = 0, -1
    for i, p in phrase_entries:
        sc = dice(intro, toks(p))
        if sc > best: best, bi = sc, i
    results[r['id']] = (bi, round(best, 3))

json.dump({k: v for k, v in results.items()}, open('work/mamre_match.json', 'w'), ensure_ascii=False)

# diff: dataset hilchos canon vs mamre-matched hilchos
ndiff = 0
for r in recs:
    ci = canon_idx(r['yad']['hilchos_he'])
    bi, sc = results[r['id']]
    if ci != bi:
        ndiff += 1
        print(f"{r['id']:14s} dataset[{ci}]={r['yad']['hilchos_en']} (sefer {r['yad']['sefer_no']})  vs  mamre[{bi}]={hilchos_list[bi][1] if bi>=0 else '?'} (sefer {hilchos_list[bi][0] if bi>=0 else '?'}) score={sc}")
print('total hilchos diffs:', ndiff)
