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

def page_lines(path):
    t = open(path, encoding='utf-8').read()
    t = re.sub(r'<br\s*/?>', '\n', t)
    t = re.sub(r'</(p|div|tr|li)>', '\n', t)
    t = re.sub(r'<[^>]+>', '', t)
    import html as H
    t = H.unescape(t)
    return [clean(re.sub(r'\s+', ' ', l)) for l in t.split('\n') if clean(l)]

HEB = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ל':30,'מ':40,'נ':50,'ס':60,'ע':70,'פ':80,'צ':90,'ק':100,'ר':200,'ש':300,'ת':400,'ך':20,'ם':40,'ן':50,'ף':80,'ץ':90}
def hebval(s):
    return sum(HEB.get(c, 0) for c in s if c in HEB)

def parse_list(path):
    entries = []
    cur = None
    n_started = 0
    for l in page_lines(path):
        m = re.match(r'^([א-ת]{1,5})\s+(.*)$', l)
        if m and hebval(m.group(1)) == n_started + 1 and len(m.group(1)) <= 4:
            n_started += 1
            if cur: entries.append(cur)
            cur = m.group(2)
        elif cur is not None and not l.startswith('משנה תורה') and 'Javascript' not in l and 'toptable' not in l:
            cur += ' ' + l
    if cur: entries.append(cur)
    return entries

aseh_entries = parse_list('../sources/mamre-hakdamah-mitzvot-aseh.html') if False else parse_list('sources/mamre-hakdamah-mitzvot-aseh.html')
lo_entries = parse_list('sources/mamre-hakdamah-mitzvot-lo-saaseh.html')
print('mamre aseh entries:', len(aseh_entries), '| lo entries:', len(lo_entries))

hilchos = json.load(open('work/mamre_hilchos_counts.json'))

def segment(entries, key):
    out = []
    idx = 0
    for hi, h in enumerate(hilchos):
        for _ in range(h[key]):
            out.append((entries[idx], hi))
            idx += 1
    assert idx == len(entries), (idx, len(entries))
    return out

aseh_seg = segment(aseh_entries, 'aseh')
lo_seg = segment(lo_entries, 'lo')

d = json.load(open('../data/mitzvot-canonical.json'))
recs = {r['id']: r for r in d['records']}

def match(records, seg):
    seg_toks = [toks(t) for t, _ in seg]
    res = {}
    for r in records:
        rt = toks(r.get('mishneh_torah_intro_he', ''))
        best, bi = 0.0, -1
        for i, st in enumerate(seg_toks):
            sc = dice(rt, st)
            if sc > best: best, bi = sc, i
        res[r['id']] = (bi, round(best, 3))
    return res

aseh_recs = [r for r in d['records'] if r['type'] == 'aseh']
lo_recs = [r for r in d['records'] if r['type'] == 'lo-saaseh']
am = match(aseh_recs, aseh_seg)
lm = match(lo_recs, lo_seg)

def canon_idx(hilchos_he):
    h = clean(hilchos_he).replace('הלכות', '').strip()
    best, bi = 0.0, -1
    for i, hh in enumerate(hilchos):
        sc = dice(toks(h), toks(hh['name']))
        if sc > best: best, bi = sc, i
    return bi if best >= 0.45 else -1

print('\n=== PLACEMENT DIFFS (dataset hilchos != Mamre Hakdamah placement) ===')
ndiff = 0
allres = {}
for r in d['records']:
    if r['type'] == 'aseh':
        bi, sc = am[r['id']]; seg = aseh_seg
    else:
        bi, sc = lm[r['id']]; seg = lo_seg
    mhi = seg[bi][1]
    allres[r['id']] = {'mamre_hilchos_idx': mhi, 'mamre_hilchos': hilchos[mhi]['name'],
                      'mamre_sefer': hilchos[mhi]['sefer'], 'score': sc,
                      'mamre_entry': seg[bi][0][:120]}
    ci = canon_idx(r['yad']['hilchos_he'])
    if ci != mhi:
        ndiff += 1
        print(f"{r['id']:14s} score={sc:5} dataset: sefer {r['yad']['sefer_no']} {r['yad']['hilchos_en']} [{ci}]  ||  mamre: sefer {hilchos[mhi]['sefer']} {hilchos[mhi]['name']} [{mhi}]")
print('total placement diffs:', ndiff)
json.dump(allres, open('work/mamre_placements.json', 'w'), ensure_ascii=False, indent=1)
low = [(k, v['score']) for k, v in allres.items() if v['score'] < 0.5]
print('low-score matches (<0.5):', len(low), low[:20])
