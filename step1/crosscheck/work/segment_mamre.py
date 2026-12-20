import re, json

ONES = {'אחת':1,'שתי':2,'שתים':2,'שתיים':2,'שלוש':3,'ארבע':4,'חמש':5,'שש':6,'שבע':7,'שמונה':8,'תשע':9}
TENS = {'עשרה':10,'עשר':10,'עשרים':20,'שלושים':30,'ארבעים':40,'חמישים':50,'שישים':60,'שבעים':70}
ONES_RE = r'(אחת|שתי|שתים|שתיים|שלוש|ארבע|חמש|שש|שבע|שמונה|תשע)'
TENS_RE = r'(עשרה|עשר|עשרים|שלושים|ארבעים|חמישים|שישים|שבעים)'

def findnum(rest, kind):
    m = re.search(ONES_RE + r'\s+ו?' + TENS_RE + r'\s+' + kind, rest)
    if m:
        o, t = ONES[m.group(1)], TENS[m.group(2)]
        return o + 10 if t == 10 else o + t
    m = re.search(ONES_RE + r'\s+' + kind, rest)
    if m: return ONES[m.group(1)]
    m = re.search(TENS_RE + r'\s+' + kind, rest)
    if m: return TENS[m.group(1)]
    if kind == 'מצוות עשה' and ('מצות עשה אחת' in rest or 'אחת מצות עשה' in rest): return 1
    if kind == 'מצוות לא תעשה' and ('מצות לא תעשה אחת' in rest or 'אחת מצות לא תעשה' in rest): return 1
    return 0

lines = [l for l in open('work/mamre-chalukah.txt').read().split('\n')]
sefer_names = ['ספר המדע','ספר אהבה','ספר זמנים','ספר נשים','ספר קדושה','ספר הפלאה','ספר זרעים','ספר עבודה','ספר הקרבנות','ספר טהרה','ספר נזקים','ספר קניין','ספר משפטים','ספר שופטים']
sefer = 0
hilchos = []
for l in lines:
    ls = l.strip()
    if ls in sefer_names:
        sefer = sefer_names.index(ls) + 1; continue
    m = re.match(r'^הלכות (.+?)\.\s*(.*)$', ls)
    if not m or sefer == 0: continue
    name, rest = m.group(1), m.group(2)
    if 'סידורן' in rest: continue
    if 'אינה מן המניין' in rest or 'אינם מן המניין' in rest:
        a = lo = 0
    elif name == 'גירושין':
        a, lo = 1, 1  # 'שתי מצוות: (א) מצות עשה... (ב) שלא יחזיר גרושתו'
    else:
        a = findnum(rest, 'מצוות עשה')
        lo = findnum(rest, 'מצוות לא תעשה')
    hilchos.append({'sefer': sefer, 'name': name, 'aseh': a, 'lo': lo})

print('hilchos:', len(hilchos), '| sum aseh:', sum(h['aseh'] for h in hilchos), '| sum lo:', sum(h['lo'] for h in hilchos))
bad = [(i,h) for i,h in enumerate(hilchos) if h['aseh']+h['lo']==0 and h['name'] not in ('עירובין','מגילה וחנוכה')]
print('zero-count hilchos (check):', [(i,h['name']) for i,h in bad])
json.dump(hilchos, open('work/mamre_hilchos_counts.json','w'), ensure_ascii=False, indent=1)
