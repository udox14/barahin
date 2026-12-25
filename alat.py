#!/usr/bin/env python3
"""Pustaka bersama proyek Syarah *Ummul Barahin* (`udox14/barahin`).
Dipakai oleh ambil.py, cari.py, cek_mutu.py, build.py, audit.py, dan cek_svg.py.
Tidak dijalankan langsung.
"""
import difflib, glob, json, os, re
try:
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
except Exception:
    pass

ROOT = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(ROOT, *a)

# ------------------------------------------------------------------ kerangka data.json
_J = None
def data():
    global _J
    if _J is None:
        _J = json.load(open(P('data.json'), encoding='utf-8'))
    return _J

def sumber():
    return data().get('SUMBER', '?')

def bab():
    return data()['BAB']

def pasal_list():
    """[(bab, pasal)] urut kitab (Muqaddimah = pn 0)."""
    return [(b, p) for b in bab() for p in b['ps']]

# Alias kompatibilitas bila ada skrip yang menyebut khuluq_list
khuluq_list = pasal_list

def pasal(pn):
    for b, p in pasal_list():
        if p['pn'] == pn:
            return b, p
    return None, None

def units():
    """{uid: (bab, pasal, unit)}"""
    return {u['id']: (b, p, u) for b, p in pasal_list() for u in p['u']}

def order():
    return [u['id'] for b, p in pasal_list() for u in p['u']]

def berkas(uid):
    b = units()[uid][0]
    return P('syarah', f"{b['bn']:03d}", f'{uid}.json')

def jilid():
    return json.load(open(P('jilid.json'), encoding='utf-8'))

def label(u):
    if u['pn'] == 0:
        return f"Muqaddimah · bagian {u['id'][1:]}"
    s = f"Pasal {u['pn']}"
    if u.get('bagn'):
        s += f" (bagian {u['bag']}/{u['bagn']})"
    return s

def plain(h):
    h = re.sub(r'</p>\s*<p[^>]*>', '\n', h or '')
    return re.sub(r'<[^>]+>', '', h).strip()

def text_len(h):
    return len(re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', h or '')).strip())

# ------------------------------------------------------------------ normalisasi Arab
DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')
WORD = re.compile(r'[ء-يٱً-ٰٟۖ-ۭـ]+')
HURUF = re.compile(r'[ء-يٱ]')

def nw(w, alif=True):
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    w = w.replace('ى', 'ي').replace('ة', 'ه').replace('ؤ', 'و').replace('ئ', 'ي').replace('ء', '')
    w = re.sub(r'[^ء-ي]', '', w)
    if not alif:
        w = w.replace('ا', '').replace('و', '').replace('ي', '')
    return w

def words(t, alif=True):
    return [x for x in (nw(m, alif) for m in WORD.findall(t or '')) if x]

def tanpa_harakat(t):
    """Teks tanpa tag, harakat, tatwil; spasi dirapikan. Dipakai membandingkan matan/syarah agar huruf tidak berubah."""
    t = re.sub(r'<[^>]+>', ' ', t or '')
    t = DIAC.sub('', t)
    t = t.replace('‏', '').replace('‎', '')
    return re.sub(r'\s+', ' ', t).strip()

def kepadatan_harakat(t):
    t = re.sub(r'<[^>]+>', '', t or '')
    h = len(HURUF.findall(t))
    return (len(DIAC.findall(t)) / h) if h else 0.0

# ------------------------------------------------------------------ Hasyiyah ad-Dasuqi & OpenITI
_HS = None
def hasyiyah():
    global _HS
    if _HS is None:
        f = P('sumber', 'hasyiyah.json')
        _HS = json.load(open(f, encoding='utf-8')).get('hlm', {}) if os.path.exists(f) else {}
    return _HS

def pg_nums(pg_str):
    if not pg_str:
        return []
    parts = [int(x) for x in str(pg_str).split('–') if x.isdigit()]
    if not parts:
        return []
    return list(range(parts[0], parts[-1] + 1))

def hasyiyah_untuk_unit(u):
    """Kembalikan [(hlm, teks)] Hasyiyah ad-Dasuqi untuk rentang halaman unit u."""
    H = hasyiyah()
    return [(p, H[str(p)]) for p in pg_nums(u.get('pg', '')) if str(p) in H]

def openiti_matan():
    f = P('sumber', 'openiti-matan.txt')
    if not os.path.exists(f):
        return ''
    lines = []
    for raw in open(f, encoding='utf-8').read().splitlines():
        if raw.startswith(('#META', '######OpenITI')):
            continue
        l = re.sub(r'^(~~|# )', '', raw)
        l = re.sub(r'PageV\d+P\d+', ' ', l)
        l = re.sub(r'\bms\d+\b', ' ', l)
        l = re.sub(r'\s+', ' ', l).strip()
        if l:
            lines.append(l)
    return '\n'.join(lines)

# ------------------------------------------------------------------ Al-Qur'an (sumber/quran.json)
_Q = None
def quran():
    global _Q
    if _Q is None:
        _Q = json.load(open(P('sumber', 'quran.json'), encoding='utf-8'))
        _Q['_w'] = {k: words(v, False) for k, v in _Q['ayat'].items()}
    return _Q

def surah_name(s):
    return quran()['surah'][int(s) - 1]['lat']

def ayat_ref_parse(r):
    m = re.fullmatch(r'(\d{1,3}):(\d{1,3})(?:-(\d{1,3}))?', (r or '').strip())
    if not m:
        return []
    s, a, b = int(m.group(1)), int(m.group(2)), int(m.group(3) or m.group(2))
    return [f'{s}:{i}' for i in range(a, b + 1)]

def ayat_match(text, ref):
    keys = ayat_ref_parse(ref)
    if not keys or not all(k in quran()['ayat'] for k in keys):
        return -1
    src = [w for k in keys for w in quran()['_w'][k]]
    qw = words(text, False)
    if not qw:
        return 0
    sm = difflib.SequenceMatcher(None, qw, src, autojunk=False)
    return sum(b.size for b in sm.get_matching_blocks()) / len(qw)

def cari_ayat(text, n=5):
    Q = quran()
    qw = words(text, False)
    if len(qw) < 2:
        return []
    first = qw[:3]
    res = []
    for k, aw in Q['_w'].items():
        if not any(w in aw for w in first):
            continue
        sm = difflib.SequenceMatcher(None, qw, aw, autojunk=False)
        r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
        if r >= 0.6:
            res.append((r, k))
    res.sort(key=lambda x: (-x[0], [int(z) for z in x[1].split(':')]))
    return res[:n]

# ------------------------------------------------------------------ tokoh
def tokoh(tambahan=True):
    f = P('syarah', 'tokoh.json')
    T = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    if tambahan:
        for g in sorted(glob.glob(P('syarah', 'tokoh-tambahan', '*.json'))):
            try:
                for k, v in json.load(open(g, encoding='utf-8')).items():
                    T.setdefault(k, v)
            except Exception:
                pass
    return T

_W = None
def tokoh_warisan():
    """Data tokoh warisan seri sebelumnya (ringkas) sebagai bahan awal saja."""
    global _W
    if _W is None:
        f = P('sumber', 'tokoh-warisan.json')
        _W = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    return _W

# ------------------------------------------------------------------ koreksi salah cetak (sumber/koreksi/*.json)
def koreksi():
    """{uid: [{salah, benar, alasan, bagian, _f}, ...]} dari sumber/koreksi/*.json.
    Field opsional 'bagian': 'mt' (matan) atau 'sr' (syarah; bawaan bila kosong dicocokkan ke salah satu yang unik)."""
    K = {}
    for f in sorted(glob.glob(P('sumber', 'koreksi', '*.json'))):
        try:
            for e in json.load(open(f, encoding='utf-8')):
                e = dict(e)
                e['_f'] = os.path.basename(f)
                K.setdefault(e.get('id'), []).append(e)
        except Exception:
            pass
    return K

def teks_benar(u, bagian, K=None):
    """Teks matan ('mt') atau syarah ('sr') unit setelah koreksi salah cetak diterapkan."""
    K = koreksi() if K is None else K
    t = u.get(bagian, '') or ''
    for e in K.get(u['id'], []):
        bg = e.get('bagian')
        if bg and bg != bagian:
            continue
        if e.get('salah') and t.count(e['salah']) == 1:
            t = t.replace(e['salah'], e.get('benar', ''))
    return t
