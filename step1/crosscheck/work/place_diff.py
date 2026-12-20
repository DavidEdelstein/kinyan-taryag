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

hilchos = json.load(open('work/mamre_pratan.json'))
phrase_entries = []
for hi, h in enumerate(hilchos):
    for pi, p in enumerate(h['phrases']):
        phrase_entries.append((hi, pi, p))

d = json.load(open('../data/mitzvot-canonical.json'))
recs = d['records']

# dataset hilchos -> mamre index mapping
mamre_names = [h['name'] for h in hilchos]
OVERRIDE = {"Hilchos Issurei HaMizbe'ach": 43, 'Hilchos Kilayim': 33, 'Hilchos Mikvaos': 62,
            'Hilchos Taaniyos': 19, 'Hilchos Tumas Ochalin': 60}
def canon_idx2(hilchos_en, hilchos_he):
    if hilchos_en in OVERRIDE: return OVERRIDE[hilchos_en]
    return canon_idx(hilchos_he)[0]
def canon_idx(hilchos_he):
    h = clean(hilchos_he).replace('הלכות', '').strip()
    best, bi = 0.0, -1
    for i, n in enumerate(mamre_names):
        sc = dice(toks(h), toks(n))
        if sc > best: best, bi = sc, i
    return bi, round(best, 2)

uniq = {}
for r in recs:
    key = r['yad']['hilchos_en']
    if key not in uniq:
        uniq[key] = canon_idx(r['yad']['hilchos_he'])
print('=== hilchos name mapping (dataset -> mamre idx, score) ===')
for k, (i, s) in sorted(uniq.items()):
    print(f'{k:45s} -> [{i}] {mamre_names[i] if i>=0 else "?"} ({s})')

print('\n=== RECORDS WHERE BEST פרטן MATCH IS IN A DIFFERENT HILCHOS ===')
out = {}
for r in recs:
    rt = toks(r.get('mishneh_torah_intro_he', ''))
    best, bhi, bpi = 0.0, -1, -1
    for hi, pi, p in phrase_entries:
        sc = dice(rt, toks(p))
        if sc > best: best, bhi, bpi = sc, hi, pi
    ci = canon_idx2(r['yad']['hilchos_en'], r['yad']['hilchos_he'])
    out[r['id']] = {'mamre_hi': bhi, 'score': round(best, 3), 'phrase': phrase_entries[[e[0] for e in phrase_entries].index(bhi)] if False else None}
    cand = [p for hi2, pi2, p in phrase_entries if hi2 == bhi and pi2 == bpi]
    out[r['id']]['phrase'] = cand[0] if cand else ''
    if ci != bhi:
        print(f"{r['id']:14s} score={best:5} dataset: {r['yad']['hilchos_en']} (sefer {r['yad']['sefer_no']}) || mamre: {mamre_names[bhi]} (sefer {hilchos[bhi]['sefer']}) | phrase: {out[r['id']]['phrase'][:60]}")
json.dump(out, open('work/pratan_match.json', 'w'), ensure_ascii=False, indent=1)
