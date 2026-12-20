import re, json, unicodedata

def clean(s):
    s = unicodedata.normalize('NFC', s or '')
    s = re.sub(r'[‎‏‪-‮⁦-⁩]', '', s)
    return s.strip()

VAL = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ך':20,'ל':30,'מ':40,'ם':40,'נ':50,'ן':50,'ס':60,'ע':70,'פ':80,'ף':80,'צ':90,'ץ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def hebnum(s):
    s = s.replace('"','').replace('׳','').replace("'",'')
    return sum(VAL[c] for c in s if c in VAL)

# ---- parse HaMichlol concordance from frozen txt ----
txt = open('sources/hamichlol-chinuch-rambam-concordance.txt').read()
parts = re.split(r'מצוה\s+([א-ת"׳\']{1,6}):', txt)
# parts[0]=intro, then alternating num, body
conc = {}   # chinuch -> list of (type, num)
names = {}
multi = []
for i in range(1, len(parts), 2):
    cn = hebnum(parts[i])
    body = parts[i+1]
    hits = re.findall(r'(עשה|לאו)\s+([א-ת"׳\']{1,6})', body)
    pairs = [('aseh' if h[0]=='עשה' else 'lo', hebnum(h[1])) for h in hits]
    conc[cn] = pairs
    names[cn] = clean(body)[:70]
    if len(pairs) != 1: multi.append((cn, pairs))
print('concordance rows:', len(conc))
print('chinuch 1..613 complete:', sorted(conc) == list(range(1, 614)))
print('rows with !=1 rambam pair:', multi)
aseh_cov = sorted(n for ps in conc.values() for t, n in ps if t == 'aseh')
lo_cov = sorted(n for ps in conc.values() for t, n in ps if t == 'lo')
print('aseh coverage count:', len(aseh_cov), 'unique:', len(set(aseh_cov)), 'missing:', [n for n in range(1, 249) if n not in set(aseh_cov)], 'dupes:', [n for n in set(aseh_cov) if aseh_cov.count(n) > 1])
print('lo coverage count:', len(lo_cov), 'unique:', len(set(lo_cov)), 'missing:', [n for n in range(1, 366) if n not in set(lo_cov)], 'dupes:', [n for n in set(lo_cov) if lo_cov.count(n) > 1])
inv = {}
for cn, ps in conc.items():
    for t, n in ps:
        inv[(t, n)] = cn

d = json.load(open('../data/mitzvot-canonical.json'))
recs = {r['id']: r for r in d['records']}
def rid(t, n): return f"{'aseh' if t=='aseh' else 'lo-saaseh'}-{n}"

appA = """aseh-212 aseh-215 aseh-227 aseh-239 aseh-154 aseh-135 aseh-152 aseh-120 aseh-123 aseh-159
aseh-160 aseh-164 aseh-165 aseh-167 aseh-168 aseh-245 aseh-127 aseh-195 aseh-180 aseh-190 aseh-222
lo-saaseh-1 lo-saaseh-2 lo-saaseh-62 lo-saaseh-320 lo-saaseh-60 lo-saaseh-87 lo-saaseh-85
lo-saaseh-194 lo-saaseh-184 lo-saaseh-120 lo-saaseh-131 lo-saaseh-211 lo-saaseh-247 lo-saaseh-43
lo-saaseh-136 lo-saaseh-135 lo-saaseh-323 lo-saaseh-110 lo-saaseh-67 lo-saaseh-312 lo-saaseh-35
lo-saaseh-36 lo-saaseh-37 lo-saaseh-270 lo-saaseh-348 lo-saaseh-336 lo-saaseh-90 lo-saaseh-316""".split()
appB = [1,2,12,26,27,30,32,35,47,54,69,70,85,100,110,111,112,142,148,155,186,195,210,215,216,219,220,
        228,241,251,279,282,297,298,300,303,304,305,313,317,321,325,336,358,391,395,479,487,496,512,513,514,524,527,540,579]

print('\n=== APPENDIX A: HaMichlol partner + current holder of that siman ===')
holder = {}
for r in d['records']:
    if r.get('chinuch') and r['chinuch'].get('number'):
        holder[r['chinuch']['number']] = r['id']
for rid_ in appA:
    t = 'aseh' if rid_.startswith('aseh') else 'lo'
    n = int(rid_.split('-')[-1])
    cn = inv.get((t, n))
    h = holder.get(cn) if cn else None
    print(f"{rid_:14s} -> chinuch {cn}  (currently held by: {h})  name: {names.get(cn,'')[:50]}")

print('\n=== APPENDIX B simanim: HaMichlol rambam partner + that record chinuch status ===')
for cn in appB:
    ps = conc.get(cn)
    if not ps: print(cn, 'NOT IN CONCORDANCE'); continue
    for t, n in ps:
        r = recs[rid(t, n)]
        cur = r.get('chinuch')
        print(f"chinuch {cn:4d} -> {rid(t,n):14s} dataset chinuch: {cur['number'] if cur else None} ({cur['method'] if cur else '-'})")

print('\n=== special records ===')
for x in ['lo-saaseh-149','aseh-17','aseh-18','lo-saaseh-198','lo-saaseh-347','lo-saaseh-304','lo-saaseh-189','lo-saaseh-190','lo-saaseh-191','lo-saaseh-315','lo-saaseh-316','lo-saaseh-317','lo-saaseh-327','lo-saaseh-328','lo-saaseh-329','lo-saaseh-262']:
    r = recs[x]
    cur = r.get('chinuch')
    print(f"{x:14s} chinuch={cur['number'] if cur else None} ({cur['method'] if cur else '-'}) desc_en: {r['description_en'][:80]}")
    if cur: print(f"{'':14s} chinuch_title_en: {cur.get('title_en','')[:80]}")
for x in ['aseh-17','aseh-18']:
    r = recs[x]
    print(f"{x}: desc_he={r['description_he'][:60]} | desc_en={r['description_en'][:70]} | chinuch_title_he={r['chinuch'].get('title_he','')[:50]} | chinuch_title_en={r['chinuch'].get('title_en','')[:60]}")
json.dump({str(k): v for k, v in conc.items()}, open('work/hamichlol_conc.json', 'w'), ensure_ascii=False)
