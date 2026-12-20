import re, json, unicodedata

def clean(s):
    s = unicodedata.normalize('NFC', s or '')
    s = re.sub(r'[‎‏‪-‮⁦-⁩]', '', s)
    return s.strip()

VAL = {'א':1,'ב':2,'ג':3,'ד':4,'ה':5,'ו':6,'ז':7,'ח':8,'ט':9,'י':10,'כ':20,'ך':20,'ל':30,'מ':40,'ם':40,'נ':50,'ן':50,'ס':60,'ע':70,'פ':80,'ף':80,'צ':90,'ץ':90,'ק':100,'ר':200,'ש':300,'ת':400}
def hebnum(s):
    s = s.replace('"','').replace('׳','').replace("'",'').replace('”','')
    return sum(VAL[c] for c in s if c in VAL)

conc, names = {}, {}
def add(cn, name, pairs):
    conc[cn] = pairs; names[cn] = name

txt = open('sources/hamichlol-chinuch-rambam-concordance.txt').read()
for m in re.finditer(r'^-\s+([א-ת]{1,5})\s+(.+?)\s+(עשה|לאו)\s+([א-ת"׳\']{1,6})\s*$', txt, re.M):
    add(hebnum(m.group(1)), clean(m.group(2)), [('aseh' if m.group(3)=='עשה' else 'lo', hebnum(m.group(4)))])
sup = open('sources/hamichlol-supplement-rows.txt').read()
for m in re.finditer(r'^\|\s*([א-ת]{1,5})\s*\|(.+?)\|[^|]*\|[^|]*\|\s*(עשה|לאו)\s+([א-ת"׳\']{1,6})\s*\|', sup, re.M):
    add(hebnum(m.group(1)), clean(m.group(2)), [('aseh' if m.group(3)=='עשה' else 'lo', hebnum(m.group(4)))])
# 487: no rambam counterpart
conc[487] = []; names[487] = 'איסור הקרבת הפסח בבמת יחיד בזמן היתר במות'

print('rows total:', len(conc), '| chinuch 1..613 complete:', sorted(conc) == list(range(1, 614)))
aseh_cov = [n for ps in conc.values() for t, n in ps if t == 'aseh']
lo_cov = [n for ps in conc.values() for t, n in ps if t == 'lo']
print('aseh: count', len(aseh_cov), 'missing', [n for n in range(1,249) if n not in aseh_cov], 'dupes', [n for n in set(aseh_cov) if aseh_cov.count(n)>1])
print('lo: count', len(lo_cov), 'missing', [n for n in range(1,366) if n not in lo_cov], 'dupes', [n for n in set(lo_cov) if lo_cov.count(n)>1])
inv = {}
for cn, ps in conc.items():
    for t, n in ps: inv[(t, n)] = cn

d = json.load(open('../data/mitzvot-canonical.json'))
recs = {r['id']: r for r in d['records']}
holder = {}
for r in d['records']:
    if r.get('chinuch') and r['chinuch'].get('number'):
        holder[r['chinuch']['number']] = r['id']
def rid(t, n): return f"{'aseh' if t=='aseh' else 'lo-saaseh'}-{n}"

appA = """aseh-212 aseh-215 aseh-227 aseh-239 aseh-154 aseh-135 aseh-152 aseh-120 aseh-123 aseh-159
aseh-160 aseh-164 aseh-165 aseh-167 aseh-168 aseh-245 aseh-127 aseh-195 aseh-180 aseh-190 aseh-222
lo-saaseh-1 lo-saaseh-2 lo-saaseh-62 lo-saaseh-320 lo-saaseh-60 lo-saaseh-87 lo-saaseh-85
lo-saaseh-194 lo-saaseh-184 lo-saaseh-120 lo-saaseh-131 lo-saaseh-211 lo-saaseh-247 lo-saaseh-43
lo-saaseh-136 lo-saaseh-135 lo-saaseh-323 lo-saaseh-110 lo-saaseh-67 lo-saaseh-312 lo-saaseh-35
lo-saaseh-36 lo-saaseh-37 lo-saaseh-270 lo-saaseh-348 lo-saaseh-336 lo-saaseh-90 lo-saaseh-316""".split()
print('\n=== APPENDIX A (51) ===')
for x in appA:
    t = 'aseh' if x.startswith('aseh') else 'lo'; n = int(x.split('-')[-1])
    cn = inv.get((t, n))
    print(f"{x:14s} -> chinuch {cn}  holder_now: {holder.get(cn)}  hamichlol_name: {names.get(cn,'')[:44]}")

appB = [1,2,12,26,27,30,32,35,47,54,69,70,85,100,110,111,112,142,148,155,186,195,210,215,216,219,220,
        228,241,251,279,282,297,298,300,303,304,305,313,317,321,325,336,358,391,395,479,487,496,512,513,514,524,527,540,579]
print('\n=== APPENDIX B check: every siman accounted for ===')
for cn in appB:
    ps = conc.get(cn)
    if cn == 487: print('chinuch 487 -> NO RAMBAM COUNTERPART (genuine difference)'); continue
    for t, n in ps:
        r = recs[rid(t, n)]; cur = r.get('chinuch')
        print(f"chinuch {cn:4d} -> {rid(t,n):14s} dataset_chinuch={cur['number'] if cur else None}")

print('\n=== FALSE-MATCH SUSPECTS (records holding simanim that belong elsewhere) ===')
for x in ['lo-saaseh-149','lo-saaseh-198','lo-saaseh-347','lo-saaseh-304','lo-saaseh-189','lo-saaseh-190','lo-saaseh-191','lo-saaseh-315','lo-saaseh-317','lo-saaseh-328']:
    r = recs[x]; cur = r.get('chinuch')
    t = 'aseh' if x.startswith('aseh') else 'lo'; n = int(x.split('-')[-1])
    print(f"{x:14s} dataset_chinuch={cur['number'] if cur else None} ({cur['method'] if cur else '-'}) | hamichlol says: {inv.get((t,n))} | desc: {r['description_en'][:60]}")
print('holder of chinuch 315:', holder.get(315), '| holder of 319:', holder.get(319), '| holder of 323:', holder.get(323), '| holder of 231:', holder.get(231))
print('inv lo-317:', inv.get(('lo', 317)), '| inv lo-315:', inv.get(('lo', 315)), '| inv lo-316:', inv.get(('lo', 316)))
print('inv aseh-17:', inv.get(('aseh', 17)), '| inv aseh-18:', inv.get(('aseh', 18)))
print('inv aseh-50:', inv.get(('aseh', 50)), '| inv aseh-51:', inv.get(('aseh', 51)), '| inv aseh-104:', inv.get(('aseh', 104)), '| inv aseh-107:', inv.get(('aseh', 107)))
print('inv aseh-168 (AppC similarity rival):', inv.get(('aseh', 168)), '| inv aseh-46:', inv.get(('aseh', 46)), '| inv aseh-102:', inv.get(('aseh', 102)), '| inv aseh-106:', inv.get(('aseh', 106)))
print('dataset aseh-168 chinuch:', recs['aseh-168'].get('chinuch'), '| aseh-46:', (recs['aseh-46'].get('chinuch') or {}).get('number'), '| aseh-102:', (recs['aseh-102'].get('chinuch') or {}).get('number'), '| aseh-106:', (recs['aseh-106'].get('chinuch') or {}).get('number'))

print('\n=== lo-148/149/150 dataset descriptions ===')
for x in ['lo-saaseh-148','lo-saaseh-149','lo-saaseh-150']:
    r = recs[x]; cur = r.get('chinuch')
    print(f"{x}: chinuch={cur['number'] if cur else None} | {r['description_en'][:110]}")
    print(f"   hamichlol inv: {inv.get(('lo', int(x.split('-')[-1])))}")

print('\n=== per-hilchos counts: dataset vs mamre ===')
mc = json.load(open('work/mamre_hilchos_counts.json'))
pratan = json.load(open('work/mamre_pratan.json'))
OVERRIDE = {"Hilchos Issurei HaMizbe'ach": 43, 'Hilchos Kilayim': 33, 'Hilchos Mikvaos': 62, 'Hilchos Taaniyos': 19, 'Hilchos Tumas Ochalin': 60}
def canon_idx(hilchos_en, hilchos_he):
    if hilchos_en in OVERRIDE: return OVERRIDE[hilchos_en]
    h = clean(hilchos_he).replace('הלכות', '').strip()
    def toks(s):
        s = re.sub(r'["\'׳״.,;:!?()\[\]{}–—\-]', ' ', s)
        return set(t for t in s.split() if len(t) > 1)
    best, bi = 0.0, -1
    for i, hh in enumerate(pratan):
        A, B = toks(h), toks(hh['name'])
        sc = 2*len(A & B)/(len(A)+len(B)) if A and B else 0
        if sc > best: best, bi = sc, i
    return bi
from collections import Counter
dc = Counter()
for r in d['records']:
    dc[canon_idx(r['yad']['hilchos_en'], r['yad']['hilchos_he'])] += 1
for i, hh in enumerate(pratan):
    want = mc[i]['aseh'] + mc[i]['lo']
    if dc.get(i, 0) != want:
        print(f"[{i}] {hh['name']}: dataset {dc.get(i,0)} vs mamre {want} (diff {dc.get(i,0)-want:+d})")
print('\n=== members of suspect hilchos ===')
for target in ['Nedarim','Shevuos','Erachin','Issurei Biah',"K'lei HaMikdash",'Beis HaBechirah','Rotzeach u\'Shmiras Nefesh','Matnos Aniyim','Avadim','Ishus']:
    ms = [r['id'] for r in d['records'] if r['yad']['hilchos_en'] == f'Hilchos {target}']
    print(f"{target} ({len(ms)}): {', '.join(ms)}")
json.dump({str(k): v for k, v in conc.items()}, open('work/hamichlol_conc.json', 'w'), ensure_ascii=False)
