#!/usr/bin/env python3
"""Unduh teks digital *Hasyiyah ad-Dasuqi 'ala Ummil Barahin* (edisi Mathba'ah 'Isa al-Babi
al-Halabi, 238 hlm., Syamilah Dzahabiyyah / thahabi.org kitab no. 25846) yang memuat
Matan + Syarah Imam as-Sanusi di bagian atas dan Hasyiyah ad-Dasuqi di bagian bawah.

  python3 sumber/ambil_thahabi.py              -> unduh semua halaman (lanjut otomatis bila terputus) + ekstrak
  python3 sumber/ambil_thahabi.py --ekstrak    -> ekstrak ulang dari HTML mentah yang sudah ada saja
  python3 sumber/ambil_thahabi.py --arsip      -> buat arsip zip sumber/thahabi-raw.zip dari HTML mentah

Hasil:
  sumber/thahabi/raw/NNNN.html       HTML mentah per halaman (tidak di-commit langsung; pakai zip bila perlu)
  sumber/thahabi.txt                 teks bersih per halaman ('@@HLM N'), dipisah baris '•-----•' antara
                                     Syarah as-Sanusi (atas) dan Hasyiyah ad-Dasuqi (bawah)
  sumber/thahabi-toc.json            daftar isi (47 bab/pasal + halaman awal) langsung dari situs
  sumber/thahabi-laporan.txt         laporan jumlah halaman, huruf, dan halaman kosong/aneh

Hanya memakai pustaka standar Python.
"""
import concurrent.futures, html, json, os, re, sys, time, urllib.error, urllib.request, zipfile

D = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(D, 'thahabi', 'raw')
BOOK = 25846
URL = f'https://thahabi.org/book/{BOOK}/read/{{}}'
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
TOTAL_HLM = 238
PEKERJA = 4
JEDA = 0.2

AR_DIGIT = str.maketrans('٠١٢٣٤٥٦٧٨٩۰۱۲۳۴۵۶۷۸۹', '01234567890123456789')
SEP_RE = re.compile(r'^[•\-\s_=*·]+$')


def unduh(n):
    req = urllib.request.Request(URL.format(n), headers={'User-Agent': UA, 'Accept-Language': 'ar,id;q=0.8,en;q=0.5'})
    for coba in range(4):
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode('utf-8', 'replace')
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return 404, ''
            time.sleep(2 * (coba + 1))
        except Exception:
            time.sleep(2 * (coba + 1))
    return 0, ''


def bersih_teks(s):
    s = html.unescape(re.sub(r'<[^>]+>', '', s))
    return re.sub(r'[ \t\u00a0]+', ' ', s).strip()


def isi_halaman(h):
    m = re.search(r'<div[^>]*\bdata-body=""[^>]*>(.*?)</div>', h, re.S)
    if not m:
        return None
    body = m.group(1)
    paras = []
    # Utamakan <p><span data-o="...">...</span></p>
    for pm in re.finditer(r'<p\b[^>]*>(.*?)</p>', body, re.S):
        t = bersih_teks(pm.group(1))
        if not t:
            continue
        if len(t) >= 8 and SEP_RE.fullmatch(t):
            paras.append('-----')
        else:
            paras.append(t)
    return paras


def ambil_toc(h):
    toc = []
    seen = set()
    for pg, lbl in re.findall(r'href="/(?:ar/)?book/' + str(BOOK) + r'/read/(\d+)"[^>]*>(.*?)</a>', h, re.S):
        lbl = bersih_teks(lbl)
        lbl = re.sub(r'\s*[٠-٩۰-۹0-9]+\s*$', '', lbl).strip()
        p = int(pg)
        if not lbl or (p, lbl) in seen:
            continue
        seen.add((p, lbl))
        toc.append({'hlm': p, 'judul': lbl})
    return toc


def ekstrak():
    files = sorted(f for f in os.listdir(RAW) if f.endswith('.html'))
    out, lap = [], []
    toc = []
    for f in files:
        n = int(f[:-5])
        h = open(os.path.join(RAW, f), encoding='utf-8').read()
        if not toc:
            toc = ambil_toc(h)
        paras = isi_halaman(h)
        if paras is None:
            lap.append(f'{n}: wadah data-body tidak ditemukan')
            continue
        if not paras:
            lap.append(f'{n}: isi kosong')
        ada_sep = '-----' in paras
        if n >= 2 and not ada_sep:
            lap.append(f'{n}: catatan — tidak ada garis pemisah syarah/hasyiyah')
        out.append(f'@@HLM {n}')
        out.extend(paras)
    txt = '\n'.join(out) + '\n'
    open(os.path.join(D, 'thahabi.txt'), 'w', encoding='utf-8').write(txt)
    if toc:
        json.dump(toc, open(os.path.join(D, 'thahabi-toc.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    n_hlm = sum(1 for l in out if l.startswith('@@HLM'))
    n_chr = sum(len(l) for l in out if not l.startswith('@@') and l != '-----')
    n_sep = sum(1 for l in out if l == '-----')
    lap.insert(0, f'{len(files)} berkas mentah, {n_hlm} halaman diekstrak, {n_sep} pemisah syarah/hasyiyah, {n_chr} huruf, {len(toc)} entri daftar isi')
    open(os.path.join(D, 'thahabi-laporan.txt'), 'w', encoding='utf-8').write('\n'.join(lap) + '\n')
    print('\n'.join(lap[:30]))
    print('tulis sumber/thahabi.txt, sumber/thahabi-toc.json, sumber/thahabi-laporan.txt')


def arsip():
    files = sorted(f for f in os.listdir(RAW) if f.endswith('.html'))
    zpath = os.path.join(D, 'thahabi-raw.zip')
    with zipfile.ZipFile(zpath, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in files:
            z.write(os.path.join(RAW, f), f)
    print(f'tulis sumber/thahabi-raw.zip ({len(files)} berkas, {os.path.getsize(zpath) // 1024} KB)')


def unduh_satu(n):
    f = os.path.join(RAW, f'{n:04d}.html')
    if os.path.exists(f) and os.path.getsize(f) > 5000:
        return n, 'skip', os.path.getsize(f)
    st, h = unduh(n)
    if st == 200 and 'data-body=""' in h:
        open(f, 'w', encoding='utf-8').write(h)
        time.sleep(JEDA)
        return n, 'ok', len(h)
    return n, f'gagal({st})', len(h)


def main():
    os.makedirs(RAW, exist_ok=True)
    if '--ekstrak' not in sys.argv and '--arsip' not in sys.argv:
        todo = [n for n in range(1, TOTAL_HLM + 1)
                if not (os.path.exists(os.path.join(RAW, f'{n:04d}.html'))
                        and os.path.getsize(os.path.join(RAW, f'{n:04d}.html')) > 5000)]
        print(f'Perlu diunduh: {len(todo)} / {TOTAL_HLM} halaman (pekerja={PEKERJA})')
        gagal = []
        done = 0
        with concurrent.futures.ThreadPoolExecutor(max_workers=PEKERJA) as ex:
            for n, st, sz in ex.map(unduh_satu, todo):
                done += 1
                if st not in ('ok', 'skip'):
                    gagal.append((n, st))
                if done % 25 == 0 or done == len(todo) or st not in ('ok', 'skip'):
                    print(f'  [{done:3d}/{len(todo)}] hlm {n:3d}: {st} ({sz // 1024} KB)', flush=True)
        if gagal:
            print('PERINGATAN gagal:', gagal)
    ekstrak()
    if '--arsip' in sys.argv or (len(os.listdir(RAW)) >= TOTAL_HLM):
        arsip()


if __name__ == '__main__':
    main()
