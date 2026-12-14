"""[#N] atıflarını doğrulanmış listeye göre (Yazar vd., Yıl) biçimine çevirir ve
metinde geçen kaynaklardan alfabetik EK-1 listesini üretir.
Kullanım: python3 araclar/atif_cevir.py <dogrulanmis_liste.md> <eski_numara_haritasi.json>"""
import re, json, sys, glob
liste, harita = sys.argv[1], sys.argv[2]
v = open(liste, encoding='utf-8').read()
ek = v.split('## EK-1')[1].split('## Çıkarılan')[0]
refs = {}   # doi -> (key, line)
entries = []
for line in ek.split('\n'):
    if not line.startswith('- '): continue
    body = line[2:]
    m = re.match(r'(.*?)\. (\d{4}[ab]?)\. ', body)
    if not m: continue
    auth, yil = m.group(1), m.group(2)
    if auth.startswith('T.C.'):
        sn = ['Strateji ve Bütçe Başkanlığı'] if 'Strateji' in auth else ['Sağlık Bakanlığı']; vd = False
    else:
        parts = re.split(r'(?<=\.), ', auth)
        vd = parts[-1].strip() == 'vd.'
        sn = [p.split(',')[0].strip() for p in parts if p.strip() != 'vd.']
    if vd or len(sn) >= 3: key = f'{sn[0]} vd., {yil}'
    elif len(sn) == 2: key = f'{sn[0]} ve {sn[1]}, {yil}'
    else: key = f'{sn[0]}, {yil}'
    d = re.search(r'DOI: (\S+)', body)
    clean = re.sub(r'\s*\*\[İsteğe bağlı:.*?\]\*', '', body)
    e = dict(key=key, line=clean, doi=d.group(1).lower() if d else None)
    entries.append(e)
    if e['doi']: refs[e['doi']] = e
kp = [e for e in entries if e['key'].startswith('Strateji')][0]
old = {int(k): d for k, d in json.load(open(harita)).items()}

def conv(m):
    toks = []
    for t in re.split(r',\s*', m.group(1)):
        t = t.strip().lstrip('#')
        if t == 'KP': toks.append(kp['key']); continue
        r = re.match(r'(\d+)[–-]#?(\d+)$', t)
        nums = range(int(r.group(1)), int(r.group(2)) + 1) if r else [int(t)]
        for n in nums:
            d = old.get(n)
            if d not in refs: raise SystemExit(f'Listede yok: #{n} ({d})')
            toks.append(refs[d]['key'])
    return '(' + '; '.join(dict.fromkeys(toks)) + ')'

kullanilan = set()
files = glob.glob('bolumler/*.md') + glob.glob('tablolar/*.md') + ['ekler/ek-2-butce-ve-gerekcesi.md']
for f in files:
    t = open(f, encoding='utf-8').read()
    t2 = re.sub(r'\[(#(?:\d+|KP)(?:[–-]#?\d+)?(?:,\s*#(?:\d+|KP)(?:[–-]#?\d+)?)*)\]', conv, t)
    # yan yana iki atıf parantezini birleştir
    t2 = re.sub(r'\(([^()]*?\d{4}[ab]?)\) \(([A-ZÇĞİÖŞÜ][^()]*?\d{4}[ab]?)\)', r'(\1; \2)', t2)
    if t2 != t: open(f, 'w', encoding='utf-8').write(t2)
    body = re.sub(r'<!--.*?-->', '', t2, flags=re.S)
    for e in entries:
        if e['key'] in body: kullanilan.add(e['key'])
def sirala(e):
    return e['line'].replace('Ç','C').replace('Ö','O').replace('Ş','S').replace('Ü','U').replace('Ğ','G').replace('İ','I').lower()
sec = sorted([e for e in entries if e['key'] in kullanilan], key=sirala)
eski = open('ekler/ek-1-kaynaklar.md', encoding='utf-8').read(); bas = eski[:eski.index('-->') + 4]
open('ekler/ek-1-kaynaklar.md', 'w', encoding='utf-8').write(bas + '\n' + '\n'.join('- ' + e['line'] for e in sec) + '\n')
print(len(sec), 'kaynak metinde kullanılıyor;', len(entries) - len(sec), 'listede olup kullanılmayan')
print('Kullanılmayanlar:', '; '.join(e['key'] for e in entries if e['key'] not in kullanilan))
