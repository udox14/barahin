#!/usr/bin/env python3
"""Bahan audit akhir untuk Syarah *Ummul Barahin*.

  python3 audit.py 1            -> audit/jilid-1.md: unit bermasalah cek_mutu, sampel acak isi,
                                   daftar SVG, dan klaim hadits yang perlu dicek ulang
  python3 audit.py 1 --sampel 4 -> jumlah sampel acak per paket (bawaan 3)
"""
import json, os, random, re, sys
import alat
import cek_mutu

a = sys.argv[1:]
if not a or not a[0].isdigit():
    print(__doc__); sys.exit()
j = int(a[0])
n = int(a[a.index('--sampel') + 1]) if '--sampel' in a else 3
T = alat.tokoh()
ids, J = cek_mutu.unit_jilid(j)
L = [f'# Audit {J["nama"] or "Ummul Barahin"}', '']

bermasalah = {}
for uid in ids:
    iss, _ = cek_mutu.check_unit(uid, T)
    if iss:
        bermasalah[uid] = iss
L.append(f'## 1. Unit yang belum lulus cek_mutu ({len(bermasalah)})')
for uid, iss in bermasalah.items():
    L.append(f'- **{uid}**: ' + ' | '.join(iss[:4]) + (' …' if len(iss) > 4 else ''))
L.append('')

pf = alat.P('paket', f'jilid-{j}.json')
L.append('## 2. Sampel acak pemeriksaan isi (matan & syarah utuh, Hasyiyah tepat, catatan kritis jujur)')
random.seed(f'barahin-{j}')
if os.path.exists(pf):
    for pk in json.load(open(pf, encoding='utf-8')):
        ada = [u for u in pk['unit'] if os.path.exists(alat.berkas(u))]
        if ada:
            s = random.sample(ada, min(n, len(ada)))
            L.append(f"- Paket {pk['paket']}: " + ', '.join(s))
else:
    ada = [u for u in ids if os.path.exists(alat.berkas(u))]
    if ada:
        L.append('- ' + ', '.join(random.sample(ada, min(n * 4, len(ada)))))
L.append('')

L.append('## 3. SVG (uji render: python3 cek_svg.py jilid-%d --foto)' % j)
for uid in ids:
    f = alat.berkas(uid)
    if os.path.exists(f):
        S = json.load(open(f, encoding='utf-8'))
        for fk in cek_mutu.PROSA:
            for m in re.finditer(r'data-bentuk="([^"]+)"', S.get(fk, '') or ''):
                L.append(f'- {uid}.{fk}: {m.group(1)}')
L.append('')

L.append('## 4. Penilaian hadits yang perlu dicek ulang (kr menyebut shahih/hasan)')
for uid in ids:
    f = alat.berkas(uid)
    if os.path.exists(f):
        kr = re.sub(r'<[^>]+>', ' ', json.load(open(f, encoding='utf-8')).get('kr', ''))
        if re.search(r'\b(shahih|hasan)\b', kr, re.I):
            L.append(f'- {uid}')
os.makedirs(alat.P('audit'), exist_ok=True)
out = alat.P('audit', f'jilid-{j}.md')
open(out, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
print('\n'.join(L[:60]))
print(f'\n… lengkap di {os.path.relpath(out, alat.ROOT)}')
