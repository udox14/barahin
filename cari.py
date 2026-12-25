#!/usr/bin/env python3
"""Pencarian untuk proyek Syarah *Ummul Barahin*.

  python3 cari.py ayat 2:255              -> teks ayat (rasm Utsmani) + terjemah Kemenag; boleh rentang 2:255-256
  python3 cari.py quran "ليس كمثله"       -> tebak rujukan ayat dari potongan teks
  python3 cari.py kitab "القدم"           -> cari frasa di Matan & Syarah Imam as-Sanusi
  python3 cari.py hasyiyah "الكم المتصل"  -> cari frasa di Hasyiyah ad-Dasuqi (sumber/hasyiyah.json)
  python3 cari.py matan "فحدوث العالم"    -> cari frasa di Matan OpenITI lengkap (pembanding)
  python3 cari.py tokoh "Sanusi"          -> cek entri tokoh di syarah/tokoh.json (+ tokoh-tambahan) & warisan
  python3 cari.py nama                    -> daftar nama ulama/kelompok yang sering disebut di syarah & hasyiyah

Ayat di syarah/penjelasan ditulis: <span class="ay" data-r="2:255">﴿…teks dari cari.py ayat…﴾</span>
(ayat ≥ 5 kata diletakkan sendiri dalam <p class="ayb">…</p>).
"""
import collections, re, signal, sys
if hasattr(signal, 'SIGPIPE'):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat

POLA_NAMA = re.compile(
    r'(?:قال|وقال|ذكر|وذكر|ذهب|ونقل|عن)\s+'
    r'((?:(?:الشيخ|الإمام|الامام|العلامة|الأستاذ|أبو|ابي|ابو)\s+)?[ء-ي]+(?:\s+(?:بن|ابن|أبي|ابو|عبد|ال)?[ء-ي]+){0,3}?)'
    r'\s*(?:رحمه|رضي|قدس|عليه|:)')


def nama_dari(t):
    out = []
    for m in POLA_NAMA.finditer(alat.tanpa_harakat(t)):
        n = re.sub(r'\s+', ' ', m.group(1)).strip()
        if 2 <= len(n) <= 45:
            out.append(n)
    return out


a = sys.argv[1:]
if not a:
    print(__doc__); sys.exit()
cmd = a[0]

if cmd == 'ayat' and len(a) > 1:
    keys = alat.ayat_ref_parse(a[1])
    Q = alat.quran()
    if not keys or not all(k in Q['ayat'] for k in keys):
        print('Rujukan tidak sah:', a[1]); sys.exit(1)
    for k in keys:
        s, _ = k.split(':')
        print('QS. %s (%s) %s' % (alat.surah_name(s), Q['surah'][int(s) - 1]['ar'], k))
        print('  AR: %s' % Q['ayat'][k])
        print('  ID: %s' % Q['id'][k])
    print('\nTempel di syarah: <span class="ay" data-r="%s">﴿%s﴾</span>' % (a[1], ' '.join(Q['ayat'][k] for k in keys)))

elif cmd == 'quran' and len(a) > 1:
    hasil = alat.cari_ayat(' '.join(a[1:]), 8)
    for r, k in hasil:
        print('%3.0f%%  %-8s %s  %s' % (r * 100, k, alat.surah_name(k.split(':')[0]), alat.quran()['ayat'][k][:90]))
    if not hasil:
        print('Tidak ditemukan (coba potongan lain yang lebih khas).')

elif cmd == 'kitab' and len(a) > 1:
    q = ' '.join(alat.words(' '.join(a[1:])))
    n = 0
    for uid in alat.order():
        b, p, u = alat.units()[uid]
        for label, txt in (('mt', u['mt']), ('sr', u['sr'])):
            if not txt:
                continue
            w = ' '.join(alat.words(txt))
            pos = w.find(q)
            if pos >= 0:
                print('%-6s [%s] Bab %d · hlm %-7s · …%s…' % (uid, label, b['bn'], u['pg'], w[max(0, pos - 40):pos + len(q) + 50]))
                n += 1
                if n >= 60:
                    print('… (60 pertama)'); sys.exit(0)
    if not n:
        print('Tidak ditemukan.')

elif cmd == 'hasyiyah' and len(a) > 1:
    q = ' '.join(alat.words(' '.join(a[1:])))
    H = alat.hasyiyah()
    n = 0
    for pg in sorted(H, key=lambda x: int(x)):
        w = ' '.join(alat.words(H[pg]))
        pos = w.find(q)
        if pos >= 0:
            print('hlm %-4s · …%s…' % (pg, w[max(0, pos - 50):pos + len(q) + 70]))
            n += 1
            if n >= 40:
                print('… (40 pertama)'); break
    if not n:
        print('Tidak ditemukan di Hasyiyah ad-Dasuqi.')

elif cmd == 'matan' and len(a) > 1:
    q = ' '.join(alat.words(' '.join(a[1:])))
    oi = alat.openiti_matan()
    w = ' '.join(alat.words(oi))
    pos = 0; n = 0
    while True:
        pos = w.find(q, pos)
        if pos < 0:
            break
        print('OpenITI · …%s…' % w[max(0, pos - 50):pos + len(q) + 70])
        pos += len(q); n += 1
        if n >= 20:
            break
    if not n:
        print('Tidak ditemukan di Matan OpenITI.')

elif cmd == 'tokoh' and len(a) > 1:
    q = ' '.join(a[1:]).lower()
    T = alat.tokoh()
    hit = [(k, v) for k, v in T.items() if q in k.lower() or q in alat.nw(v.get('ar', ''))]
    for k, v in hit[:20]:
        print(f'[tokoh.json] {k} · {v.get("w", "")} · {v.get("ar", "")}\n   {v.get("ket", "")[:300]}')
    W = alat.tokoh_warisan()
    hw = [(k, v) for k, v in W.items() if q in k.lower()]
    for k, v in hw[:10]:
        print(f'[warisan — bahan saja, tulis ulang lebih lengkap] {k} · {v.get("w", "")}\n   {v.get("ket", "")[:300]}')
    if not hit and not hw:
        print('Belum ada. Tambahkan ke syarah/tokoh-tambahan/<agen>.json (format di PANDUAN.md §4).')

elif cmd == 'nama':
    c = collections.Counter()
    if len(a) > 1:
        U = alat.units()
        ids = [x for x in alat.order() if x == a[1] or re.fullmatch(re.escape(a[1]) + r'[a-z]?', x)]
        for x in ids:
            c.update(nama_dari(U[x][2]['mt'] + '\n' + U[x][2]['sr']))
    else:
        for x in alat.order():
            u = alat.units()[x][2]
            c.update(nama_dari(u['mt'] + '\n' + u['sr']))
    for n, j in c.most_common(120 if len(a) == 1 else 40):
        print(f'{j:4d}  {n}')
    print(f'({len(c)} nama berbeda; pola otomatis — periksa manual)')
else:
    print(__doc__)
