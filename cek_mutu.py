#!/usr/bin/env python3
"""Gerbang mutu Syarah *Ummul Barahin* (target: TOTAL ISSUES: 0). Dijalankan sendiri oleh
agen penulis setiap selesai satu unit.

  python3 cek_mutu.py p10             -> satu unit
  python3 cek_mutu.py p43             -> seluruh bagian pasal 43 (+ kuota SVG, anti-boilerplate)
  python3 cek_mutu.py m1              -> Muqaddimah bagian 1
  python3 cek_mutu.py bab 2           -> syarah/002/bab.json
  python3 cek_mutu.py buku            -> syarah/buku.json
  python3 cek_mutu.py tokoh           -> mutu entri syarah/tokoh.json + tokoh-tambahan/
  python3 cek_mutu.py --paket 1 3     -> semua unit paket 3 Jilid 1 (--lengkap = cek juga yg belum ada)
  python3 cek_mutu.py --jilid 1       -> seluruh Jilid 1 lengkap
  python3 cek_mutu.py --semua         -> seluruh kitab lengkap
"""
import collections, difflib, glob, html.parser, json, os, re, sys
import alat

# ------------------------------------------------------------------ ambang (hanya diubah atas izin Udox)
def clamp(x, a, b):
    return max(a, min(b, int(x)))

def AMBANG(L):
    return dict(
        mf=clamp(L / 450, 3, 8), mf_max=16,
        ik=320,
        ex=clamp(1.0 * L, 700, 4200), h4=2 + (L > 2200) + (L > 3400),
        sb=clamp(0.26 * L, 280, 1100),  # Syubhat & Jawabannya
        pp_rawan=220,                   # Peta Pendapat & Aliran Kalam bila ada tema khilaf/aliran
        kr_hadits=250,                  # Catatan Kritis & Takhrij bila ada hadits
        uj=3,                           # Uji Paham Aqidah minimal 3 soal <details class="uji-q">
        harakat=0.58,                   # rasio harakat per huruf pada mt[].ar dan sr[].ar
        tr=0.95,                        # panjang terjemah >= 0,95 × panjang teks Arab tanpa harakat
        pt_maks=75,                     # kata Arab maksimal per potongan
    )

def Q_HASYIYAH(hs_len):
    return 0 if hs_len < 1500 else (1 if hs_len < 15000 else 2)

SVG_PER_PASAL = 1

HADITS = re.compile(r'الحديث|في الخبر|فى الخبر|قال رسول الله|قال النبي|قال النبى|أن رسول الله|أن النبي|أن النبى|عن النبي|عن النبى|عن رسول الله|عليه الصلاة والسلام:?\s*"|صلى الله عليه وسلم:?\s*"|ﷺ')
RAWAN = re.compile(r'كرامة|كرامات|الكشف|مكاشف|المعتزلة|المجسمة|الفلاسفة|الطبائعية|الدهرية|التسلسل|الدور|خلق القرآن|الكلام النفسي|الرؤية|الكسب|الإحراق|النار|الجنة|أفعال العباد|الوحدانية|الكم المتصل|الكم المنفصل')
DERAJAT_KATA = re.compile(r"shahih|hasan|dha'if|lemah|palsu|maudhu'|tidak ditemukan|tidak berasal|tanpa asal|tidak ada asalnya|munkar|mauquf|mursal", re.I)

JARGON_BARAT = re.compile(
    r'\b(epistemolog\w*|ontolog\w*|eksistensial\w*|pedagogi\w*|hermeneutik\w*|'
    r'diskursus|paradigma|konstruksi sosial|fenomenolog\w*|hegemoni|normativitas|historisitas)\b', re.I)
INTERNAL_WORD = re.compile(r'\b(unit\s+ini|unit\s+[pm]\d+|halaman\s+ini|di\s+halaman\s+(?:ini|lain|berikut)|'
                           r'field\s+\w+|\b[pm]\d+[a-z]?\b(?=\s|[.,;:)]))', re.I)

KATALOG_SVG = {
    'pohon', 'sungai', 'timeline', 'peta', 'spektrum', 'timbangan', 'perisai', 'cermin', 'kosmos', 'lingkaran',
    'radial', 'venn', 'tangga', 'piramida', 'gunung', 'jembatan', 'siklus', 'gelombang', 'naskah', 'simpul',
    'matriks', 'kartu', 'alur',
}
SV_CLASSES = {
    'sv-box', 'sv-acc', 'sv-q', 'sv-gold', 'sv-bad', 'sv-bg',
    'sv-acc-2', 'sv-gold-2', 'sv-q-2', 'sv-bad-2',
    'sv-acc-f', 'sv-gold-f', 'sv-q-f', 'sv-bad-f', 'sv-ink-f', 'sv-on',
    'sv-ln', 'sv-ln-acc', 'sv-ln-gold', 'sv-ln-q', 'sv-ln-bad',
    'sv-tk', 'sv-tp', 'sv-dash', 'sv-dot', 'sv-rd', 'sv-ns', 'sv-o3', 'sv-o6',
    'sv-arw', 'sv-arw-acc', 'sv-arw-gold',
    'sv-st-acc', 'sv-st-gold', 'sv-st-q', 'sv-st-bad', 'sv-st-bg', 'sv-st-soft', 'sv-st-0', 'sv-st-5',
    'sv-t', 'sv-s', 'sv-n', 'sv-h', 'sv-big', 'sv-lb', 'sv-cn', 'sv-sub', 'sv-ar', 'sv-ar-s',
    'sv-b', 'sv-i', 'sv-mid', 'sv-end',
    'sv-acc-t', 'sv-q-t', 'sv-gold-t', 'sv-bad-t',
}
SV_KUAT = {'sv-acc-f', 'sv-gold-f', 'sv-q-f', 'sv-bad-f', 'sv-acc-2', 'sv-gold-2', 'sv-q-2', 'sv-bad-2',
           'sv-ln-acc', 'sv-ln-gold', 'sv-ln-q', 'sv-ln-bad'}
VOID_TAGS = {'br', 'hr', 'img', 'input', 'meta', 'link', 'path', 'circle', 'ellipse', 'rect', 'line', 'polygon', 'polyline', 'col', 'source', 'stop', 'use'}

UNIT_FIELDS = {'id', 'title', 'mt', 'sr', 'ik', 'mf', 'mfn', 'ex', 'pp', 'sb', 'kr', 'nt', 'uj', 'catatan'}
PROSA = ('ik', 'mf', 'ex', 'pp', 'sb', 'kr', 'nt', 'uj')
BAB_FIELDS = {'bn', 'id', 'intro', 'ks', 'catatan'}
BUKU_FIELDS = {'pengantar', 'biografi', 'metode', 'istilah', 'peta', 'catatan'}
BUKU_MIN = {'pengantar': 900, 'biografi': 1500, 'metode': 1200, 'istilah': 1200, 'peta': 400}

# ------------------------------------------------------------------ verifikasi kutipan Hasyiyah ad-Dasuqi
_HS_IDX = None
def _hs_index():
    global _HS_IDX
    if _HS_IDX is None:
        W, PG = [], []
        H = alat.hasyiyah()
        for pg in sorted(H, key=lambda x: int(x)):
            for w in alat.words(H[pg]):
                W.append(w); PG.append(int(pg))
        G = collections.defaultdict(list)
        for i in range(len(W) - 3):
            G[tuple(W[i:i + 4])].append(i)
        _HS_IDX = (W, PG, G)
    return _HS_IDX

def find_hs_quote(q):
    W, PG, G = _hs_index()
    qw = alat.words(q)
    if len(qw) < 4:
        return 0.0, []
    best = (0.0, None)
    seen = set()
    for off in range(0, len(qw) - 3):
        for p in G.get(tuple(qw[off:off + 4]), [])[:400]:
            s = max(0, p - off)
            if s in seen:
                continue
            seen.add(s)
            win = W[s:s + len(qw) + 4]
            sm = difflib.SequenceMatcher(None, qw, win, autojunk=False)
            r = sum(b.size for b in sm.get_matching_blocks()) / len(qw)
            if r > best[0]:
                best = (r, s)
            if r >= 0.99:
                break
    if best[1] is None:
        return 0.0, []
    s = best[1]
    pages = sorted(set(PG[s:min(len(PG), s + len(qw) + 2)]))
    return best[0], pages

def check_hs_quotes(S, u, issues, uid, muq):
    nq = 0
    for fk in PROSA:
        h = S.get(fk, '')
        if not h or 'class="dalil"' not in h:
            continue
        for m in re.finditer(r'<figure class="dalil"><p class="dq" lang="ar">(.*?)</p><figcaption>(.*?)</figcaption><cite>(.*?)</cite></figure>', h, re.S):
            nq += 1
            q, cap, cite = m.group(1), m.group(2), m.group(3)
            if not re.search(r'Dasuqi|Hasyiyah', cite, re.I):
                issues.append(f'{uid}.{fk} [KUTIPAN] <figure class="dalil"> hanya untuk nukilan Hasyiyah ad-Dasuqi (cite={cite})')
                continue
            if alat.text_len(cap) < 25:
                issues.append(f'{uid}.{fk} [KUTIPAN] <figcaption> terjemah kutipan terlalu pendek')
            r, pages = find_hs_quote(q)
            if r < 0.90:
                issues.append(f'{uid}.{fk} [KUTIPAN] tidak cocok dengan sumber/hasyiyah.json (rasio {r:.2f}): {re.sub(r"\s+", " ", q)[:60]}')
            else:
                cnums = [int(x) for x in re.findall(r'\d+', cite)]
                if not cnums or not any(abs(p - c) <= 1 for p in pages for c in cnums):
                    issues.append(f'{uid}.{fk} [KUTIPAN] halaman cite="{cite}" tidak cocok, ditemukan di hlm. {pages[:3]}')
        # pastikan tidak ada <figure class="dalil"> berformat rusak
        if h.count('<figure class="dalil">') != len(re.findall(r'<figure class="dalil"><p class="dq" lang="ar">.*?</p><figcaption>.*?</figcaption><cite>.*?</cite></figure>', h, re.S)):
            issues.append(f'{uid}.{fk} [KUTIPAN] format wajib <figure class="dalil"><p class="dq" lang="ar">…</p><figcaption>…</figcaption><cite>Hasyiyah ad-Dasuqi, hlm. NN</cite></figure>')
    if not muq:
        hs_len = sum(len(t) for _, t in alat.hasyiyah_untuk_unit(u))
        need_q = Q_HASYIYAH(hs_len)
        if nq < need_q:
            issues.append(f'{uid}.ex [HASYIYAH] butuh minimal {need_q} kutipan <figure class="dalil"> dari Hasyiyah ad-Dasuqi (dapat {nq})')


class TagChecker(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(); self.stack = []; self.errs = []
    def handle_starttag(self, tag, attrs):
        if tag not in VOID_TAGS:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if tag in VOID_TAGS:
            return
        if not self.stack:
            self.errs.append(f'tag tutup berlebih </{tag}>')
        elif self.stack[-1] == tag:
            self.stack.pop()
        else:
            self.errs.append(f'tag tidak seimbang: harap </{self.stack[-1]}>, dapat </{tag}>')
            if tag in self.stack:
                while self.stack and self.stack[-1] != tag:
                    self.stack.pop()
                if self.stack:
                    self.stack.pop()
    def done(self):
        return self.errs + [f'tag <{t}> tidak ditutup' for t in reversed(self.stack)]


def tag_balance(h):
    p = TagChecker()
    try:
        p.feed(h or '')
    except Exception as e:
        return [f'HTML rusak: {e}']
    return p.done()


def check_svgs(h, issues, prefix):
    bentuk = []
    for fm in re.finditer(r'<figure\b([^>]*)>(.*?)</figure>', h or '', re.S):
        if '<svg' not in fm.group(2):
            continue
        if 'class="viz"' not in fm.group(1):
            issues.append(f'{prefix} [SVG] wadah wajib <figure class="viz">')
        if not re.search(r'<p class="vt">[^<]{6,}</p>', fm.group(2)):
            issues.append(f'{prefix} [SVG] wajib judul <p class="vt">…</p>')
        if not re.search(r'<figcaption>[^<]{40,}', fm.group(2)):
            issues.append(f'{prefix} [SVG] wajib <figcaption> ≥ 40 huruf')
    if h and '<svg' in h and not re.search(r'<figure\b[^>]*class="viz"', h):
        issues.append(f'{prefix} [SVG] SVG harus dibungkus <figure class="viz">')
    for m in re.finditer(r'<svg\b([^>]*)>(.*?)</svg>', h or '', re.S | re.I):
        attrs, body = m.group(1), m.group(2)
        mb = re.search(r'data-bentuk="([^"]+)"', attrs)
        b = mb.group(1) if mb else ''
        if not mb:
            issues.append(f'{prefix} [SVG] wajib data-bentuk="…" dari katalog SVG.md')
        elif b not in KATALOG_SVG:
            issues.append(f'{prefix} [SVG] data-bentuk="{b}" tidak ada di katalog')
        bentuk.append(b)
        vb = re.search(r'viewBox="0 0 (\d+(?:\.\d+)?) (\d+(?:\.\d+)?)"', attrs)
        if not vb or not (640 <= float(vb.group(1)) <= 760) or not (160 <= float(vb.group(2)) <= 560):
            issues.append(f'{prefix} [SVG] viewBox wajib "0 0 W H", W 640–760, H 160–560')
        if 'role="img"' not in attrs or 'aria-label="' not in attrs:
            issues.append(f'{prefix} [SVG] wajib role="img" dan aria-label')
        if re.search(r'#[0-9a-fA-F]{3,6}\b', attrs + body):
            issues.append(f'{prefix} [SVG] dilarang warna #hex')
        if re.search(r'\b(?:fill|stroke|stop-color|color)="(?!none"|url\()[^"]+"', body):
            issues.append(f'{prefix} [SVG] dilarang atribut warna langsung; pakai kelas sv-*')
        if re.search(r'\sstyle="', attrs + body):
            issues.append(f'{prefix} [SVG] dilarang style="…"')
        if re.search(r'font-size="(?:[0-9](?:\.\d+)?|10(?:\.\d+)?)"', body):
            issues.append(f'{prefix} [SVG] font-size < 11 dilarang')
        if re.search(r'<(?:image|foreignObject|script)\b', body):
            issues.append(f'{prefix} [SVG] dilarang <image>/<foreignObject>/<script>')
        if re.search(r'<text[^>]*>[^<]*ﷺ', body):
            issues.append(f'{prefix} [SVG] jangan tulis ﷺ di dalam SVG')
        kelas = {c for cm in re.finditer(r'class="([^"]+)"', body) for c in cm.group(1).split()}
        for c in sorted(kelas - SV_CLASSES):
            issues.append(f'{prefix} [SVG] kelas tidak resmi "{c}"')
        if not (kelas & SV_KUAT) and 'url(#' not in body:
            issues.append(f'{prefix} [SVG] terlalu kusam: pakai minimal satu warna kuat (lihat SVG.md)')
        rects = len(re.findall(r'<rect\b', body)); curves = len(re.findall(r'<(?:circle|ellipse|path|polygon)\b', body))
        if curves == 0:
            issues.append(f'{prefix} [SVG] minimal 1 circle/ellipse/path/polygon')
        if b not in ('matriks', 'kartu') and rects >= 4 and rects / max(1, rects + curves) >= 0.6:
            issues.append(f'{prefix} [SVG] terlalu monoton (kotak ≥ 60%)')
        if len(re.findall(r'<text\b', body)) > 34:
            issues.append(f'{prefix} [SVG] terlalu padat (> 34 teks)')
        for idm in re.finditer(r'\bid="([^"]+)"', body):
            if not re.fullmatch(r'[a-z0-9]+-[a-z0-9-]+', idm.group(1)):
                issues.append(f'{prefix} [SVG] id "{idm.group(1)}" wajib berawalan unik, mis. "p10-g"')
    return bentuk


def check_ayat(h, issues, prefix):
    for m in re.finditer(r'<span\s+class="ay"\s+data-r="([^"]+)"[^>]*>(.*?)</span>', h or '', re.S):
        ref, txt = m.group(1), re.sub(r'<[^>]+>', '', m.group(2))
        r = alat.ayat_match(txt, ref)
        if r < 0:
            issues.append(f'{prefix} [AYAT] rujukan tidak sah: {ref}')
        elif r < 0.90:
            issues.append(f'{prefix} [AYAT] teks QS. {ref} hanya cocok {r:.2f} (salin dari cari.py ayat {ref})')
        if len(alat.words(txt)) >= 5 and '<p class="ayb">' not in h[max(0, m.start() - 40):m.start()]:
            issues.append(f'{prefix} [AYAT] ayat QS. {ref} ≥ 5 kata wajib dalam <p class="ayb">')


def check_tokoh_entri(k, v):
    e = []
    if not isinstance(v, dict):
        return [f'tokoh "{k}": format salah']
    if not v.get('ar') or not alat.DIAC.search(v.get('ar', '')):
        e.append(f'tokoh "{k}": "ar" (nama Arab berharakat) wajib')
    if not v.get('w'):
        e.append(f'tokoh "{k}": "w" (wafat/masa hidup) wajib, mis. "w. 895 H"')
    if alat.text_len(v.get('ket', '')) < 300:
        e.append(f'tokoh "{k}": "ket" minimal 300 huruf (dapat {alat.text_len(v.get("ket", ""))})')
    if alat.text_len(v.get('kt', '')) < 35:
        e.append(f'tokoh "{k}": "kt" (ciri khas / karya utama / kata hikmah) minimal 35 huruf')
    for x in v:
        if x not in ('ar', 'w', 'ket', 'kt'):
            e.append(f'tokoh "{k}": field tidak dikenal "{x}"')
    return e


def check_prosa(h, issues, prefix, T):
    if not h:
        return
    for e in tag_balance(h):
        issues.append(f'{prefix} [HTML] {e}')
    if re.search(r'<a\s+href="#', h):
        issues.append(f'{prefix} [LARANGAN] jangan pakai <a href="#…">')
    plain = re.sub(r'<[^>]+>', ' ', h)
    m = JARGON_BARAT.search(plain)
    if m:
        issues.append(f'{prefix} [GAYA] jargon akademis Barat: "{m.group(0)}"')
    m = INTERNAL_WORD.search(plain)
    if m:
        issues.append(f'{prefix} [GAYA] istilah internal terbawa ke pembaca: "{m.group(0)}" (pakai "bahasan ini", "pasal ke-10")')
    if re.search(r'\btobat\b', plain, re.I):
        issues.append(f'{prefix} [EJAAN] tulis "taubat"')
    if re.search(r"\bAl-?Quran\b|\bAlqur'an\b", plain):
        issues.append(f"{prefix} [EJAAN] tulis \"Al-Qur'an\"")
    for tm in re.finditer(r'<b\s+class="tkh"\s+data-t="([^"]+)"', h):
        if tm.group(1) not in T:
            issues.append(f'{prefix} [TOKOH] kunci "{tm.group(1)}" belum ada di tokoh.json / tokoh-tambahan/')
    check_ayat(h, issues, prefix)


def check_pairs(S, u, issues, uid, bagian, A, T):
    """Validasi field 'mt' (matan) atau 'sr' (syarah) yang berupa list [{"ar","id"}, ...]."""
    raw_asli = (u.get(bagian) or '').strip()
    pairs = S.get(bagian)
    if not raw_asli:
        if pairs:
            issues.append(f'{uid}.{bagian}: unit ini tidak memiliki {bagian} di data.json')
        return
    if not isinstance(pairs, list) or not pairs:
        issues.append(f'{uid}.{bagian}: wajib daftar potongan [{{"ar": …, "id": …}}, …]')
        return
    ar_all, id_len = [], 0
    for i, x in enumerate(pairs, 1):
        if not isinstance(x, dict) or set(x) - {'ar', 'id'} or not x.get('ar') or not x.get('id'):
            issues.append(f'{uid}.{bagian}[{i}]: wajib {{"ar": "…", "id": "…"}} dan keduanya terisi')
            continue
        for e in tag_balance(x['ar']) + tag_balance(x['id']):
            issues.append(f'{uid}.{bagian}[{i}] [HTML] {e}')
        if re.search(r'<(?!/?(?:span|b)\b)', x['ar']):
            issues.append(f'{uid}.{bagian}[{i}].ar: hanya boleh tag <span class="hd|qw|ay"> / <b class="tkh">')
        kd = len(alat.words(x['ar']))
        if kd > A['pt_maks']:
            issues.append(f'{uid}.{bagian}[{i}].ar: {kd} kata > {A["pt_maks"]}; pecah jadi potongan lebih pendek')
        if alat.kepadatan_harakat(x['ar']) < A['harakat'] and len(alat.HURUF.findall(x['ar'])) >= 8:
            issues.append(f'{uid}.{bagian}[{i}].ar: harakat belum lengkap (rasio {alat.kepadatan_harakat(x["ar"]):.2f} < {A["harakat"]})')
        for tm in re.finditer(r'data-t="([^"]+)"', x['ar']):
            if tm.group(1) not in T:
                issues.append(f'{uid}.{bagian}[{i}].ar [TOKOH] kunci "{tm.group(1)}" belum ada')
        ar_all.append(x['ar'])
        id_len += alat.text_len(x['id'])
        check_prosa(x['id'], issues, f'{uid}.{bagian}[{i}].id', T)

    asli = alat.tanpa_harakat(alat.teks_benar(u, bagian))
    baru = alat.tanpa_harakat(' '.join(ar_all))
    if asli != baru:
        a, b = asli.split(), baru.split()
        j = next((i for i in range(min(len(a), len(b))) if a[i] != b[i]), min(len(a), len(b)))
        nama = 'MATAN' if bagian == 'mt' else 'SYARAH'
        issues.append(f'{uid}.{bagian} [{nama}] gabungan potongan ≠ sumber (setelah koreksi sumber/koreksi/). '
                      f'Beda mulai kata ke-{j + 1}: asli «{" ".join(a[j:j + 6])}» · tulisan «{" ".join(b[j:j + 6])}»')
    if id_len < A['tr'] * len(asli):
        issues.append(f'{uid}.{bagian}: terjemah terlalu pendek ({id_len} huruf < {A["tr"]:.2f} × {len(asli)} huruf Arab)')


def check_koreksi(uid, u, issues):
    for e in alat.koreksi().get(uid, []):
        p = f'{uid} [KOREKSI {e["_f"]}]'
        if set(e) - {'id', 'salah', 'benar', 'alasan', 'bagian', '_f'}:
            issues.append(f'{p} field hanya id, salah, benar, alasan, bagian')
        bg = e.get('bagian')
        if bg and bg not in ('mt', 'sr'):
            issues.append(f'{p} bagian harus "mt" atau "sr"'); continue
        s, b = e.get('salah', ''), e.get('benar', '')
        if not s or not b or s == b:
            issues.append(f'{p} "salah" dan "benar" wajib diisi dan berbeda'); continue
        if bg:
            n = (u.get(bg) or '').count(s)
        else:
            n = (u.get('mt') or '').count(s) + (u.get('sr') or '').count(s)
        if n != 1:
            issues.append(f'{p} "{s}" muncul {n}×; tambahkan kata sekitarnya / isi field "bagian"'); continue
        if alat.DIAC.search(s + b):
            issues.append(f'{p} tulis tanpa harakat')
        a1, b1 = alat.tanpa_harakat(s), alat.tanpa_harakat(b)
        beda = sum(1 for x in difflib.ndiff(a1, b1) if x[0] in '+-')
        if beda > 40 and bg != 'mt':
            issues.append(f'{p} perubahan terlalu besar ({beda} huruf) — kecuali melengkapi matan dari OpenITI (bagian: "mt")')
        if alat.text_len(e.get('alasan', '')) < 15:
            issues.append(f'{p} "alasan" wajib (≥ 15 huruf)')


def svg_count(S):
    return sum(len(re.findall(r'<svg\b', S.get(f, '') or '')) for f in PROSA)


def check_unit(uid, T):
    issues = []
    U = alat.units()
    if uid not in U:
        return [f'{uid}: tidak ada di data.json'], 0
    b, p, u = U[uid]
    f = alat.berkas(uid)
    if not os.path.exists(f):
        return [f'{uid}: berkas {os.path.relpath(f, alat.ROOT)} belum ada'], 0
    try:
        S = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        return [f'{uid}: JSON rusak ({e})'], 0
    A = AMBANG(u['len'])
    muq = p['pn'] == 0
    pertama = u['bag'] in (0, 1)
    terakhir = u['bag'] == u['bagn']

    for fk in S:
        if fk not in UNIT_FIELDS:
            issues.append(f'{uid}: field tidak dikenal "{fk}"')
    if S.get('id') != uid:
        issues.append(f'{uid}: "id" harus "{uid}"')
    if not S.get('title') or not (2 <= len(S['title'].split()) <= 10):
        issues.append(f'{uid}: title wajib 2–10 kata')

    check_koreksi(uid, u, issues)
    check_pairs(S, u, issues, uid, 'mt', A, T)
    check_pairs(S, u, issues, uid, 'sr', A, T)

    for fk in PROSA:
        if S.get(fk):
            check_prosa(S[fk], issues, f'{uid}.{fk}', T)
            check_svgs(S[fk], issues, f'{uid}.{fk}')

    mf = S.get('mf', '')
    if mf:
        if re.search(r'<t(?:head|body)\b', mf, re.I):
            issues.append(f'{uid}.mf: dilarang <thead>/<tbody>')
        if not re.match(r'^<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>', mf.strip()):
            issues.append(f'{uid}.mf: header harus persis <table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr>')
        rows = len(re.findall(r'<tr><td>', mf))
        if rows < A['mf']:
            issues.append(f'{uid}.mf: minimal {A["mf"]} baris (dapat {rows})')
        if rows > A['mf_max']:
            issues.append(f'{uid}.mf: maksimal {A["mf_max"]} baris (dapat {rows})')
        if S.get('mfn') != rows:
            issues.append(f'{uid}.mfn: harus {rows}')
    else:
        issues.append(f'{uid}.mf: tabel kosakata wajib')

    if not muq and pertama and alat.text_len(S.get('ik', '')) < A['ik']:
        issues.append(f'{uid}.ik: bagian pertama pasal wajib Inti Pasal ≥ {A["ik"]} huruf (dapat {alat.text_len(S.get("ik", ""))})')
    if not pertama and S.get('ik'):
        issues.append(f'{uid}.ik: Inti Pasal hanya di bagian pertama')

    ex = S.get('ex', '')
    ex_prose = re.sub(r'<svg\b.*?</svg>', '', ex, flags=re.S)
    if alat.text_len(ex_prose) < A['ex']:
        issues.append(f'{uid}.ex: minimal {A["ex"]} huruf di luar SVG (dapat {alat.text_len(ex_prose)})')
    if len(re.findall(r'<h4>\s*\d+\.', ex)) < A['h4']:
        issues.append(f'{uid}.ex: minimal {A["h4"]} subjudul <h4>N. …</h4>')
    check_hs_quotes(S, u, issues, uid, muq)

    asli = alat.tanpa_harakat((u.get('mt') or '') + ' ' + (u.get('sr') or ''))
    pp = S.get('pp', '')
    if not muq:
        if RAWAN.search(asli) and alat.text_len(pp) < A['pp_rawan']:
            issues.append(f'{uid}.pp: teks memuat tema khilaf/aliran kalam → Peta Pendapat & Aliran minimal {A["pp_rawan"]} huruf')
        if pp and not re.search(r'class="(?:tbl|cards)\b', pp):
            issues.append(f'{uid}.pp: wajib memuat tabel <div class="tbl pp"> atau .cards')
        sb = S.get('sb', '')
        if alat.text_len(sb) < A['sb']:
            issues.append(f'{uid}.sb: Syubhat & Jawabannya minimal {A["sb"]} huruf (dapat {alat.text_len(sb)})')
        if sb and 'class="syubhat"' not in sb:
            issues.append(f'{uid}.sb: wajib memuat blok <div class="syubhat"> (.sy-q dan .sy-a)')

    kr = S.get('kr', '')
    if HADITS.search(asli) and re.search(r'الحديث|الخبر|قال رسول|قال النبي|صلى الله عليه وسلم|ﷺ', asli):
        if alat.text_len(kr) < A['kr_hadits']:
            issues.append(f'{uid}.kr: teks memuat hadits → Catatan Kritis ≥ {A["kr_hadits"]} huruf tentang derajatnya')
        elif not DERAJAT_KATA.search(re.sub(r'<[^>]+>', ' ', kr)):
            issues.append(f'{uid}.kr: sebutkan derajat hadits yang dikutip (shahih/hasan/dha\'if/palsu/tidak ditemukan …)')

    nt, uj = S.get('nt', ''), S.get('uj', '')
    if not muq and terakhir:
        if not nt:
            issues.append(f'{uid}.nt: bagian terakhir pasal wajib Miskonsepsi')
        n_q = len(re.findall(r'<details\s+class="uji-q"', uj))
        if 'class="uji"' not in uj or n_q < A['uj']:
            issues.append(f'{uid}.uj: bagian terakhir pasal wajib Uji Paham <div class="uji"> ≥ {A["uj"]} <details class="uji-q"> (dapat {n_q})')
    if nt and ('class="nb nb-k"' not in nt or 'class="kr"' not in nt):
        issues.append(f'{uid}.nt: format <section class="nb nb-k"> berisi .kr (Keliru / Yang benar)')
    if uj and not terakhir:
        issues.append(f'{uid}.uj: Uji Paham Aqidah hanya di bagian terakhir pasal')
    return issues, svg_count(S)


def check_pasal(pn, T, lengkap=True):
    b, p = alat.pasal(pn)
    if not p:
        return [f'pasal {pn} tidak ada']
    issues, nsvg, seen = [], 0, {}
    for u in p['u']:
        if not lengkap and not os.path.exists(alat.berkas(u['id'])):
            continue
        ui, n = check_unit(u['id'], T)
        issues += ui; nsvg += n
        if os.path.exists(alat.berkas(u['id'])):
            try:
                S = json.load(open(alat.berkas(u['id']), encoding='utf-8'))
            except Exception:
                continue
            for fk in ('ex', 'pp', 'sb', 'kr'):
                for pm in re.findall(r'<p>(.*?)</p>', S.get(fk, ''), re.S):
                    sig = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', pm)).strip().lower()
                    if len(sig) >= 140:
                        if sig in seen and seen[sig] != u['id']:
                            issues.append(f'{u["id"]}.{fk} [BOILERPLATE] paragraf identik dengan {seen[sig]}')
                        seen.setdefault(sig, u['id'])
    if pn and nsvg > SVG_PER_PASAL:
        issues.append(f'pasal {pn} [SVG KUOTA] {nsvg} SVG > {SVG_PER_PASAL} per pasal')
    return issues


def check_bab(bn, T):
    f = alat.P('syarah', f'{bn:03d}', 'bab.json')
    if not os.path.exists(f):
        return [f'Bab {bn}: {os.path.relpath(f, alat.ROOT)} belum ada']
    try:
        S = json.load(open(f, encoding='utf-8'))
    except Exception as e:
        return [f'Bab {bn}: JSON rusak ({e})']
    issues = [f'Bab {bn}: field tidak dikenal "{fk}"' for fk in S if fk not in BAB_FIELDS]
    if S.get('bn') != bn:
        issues.append(f'Bab {bn}: "bn" harus {bn}')
    if not S.get('id'):
        issues.append(f'Bab {bn}: "id" wajib')
    mi = 350 if bn == 0 else 500
    if alat.text_len(S.get('intro', '')) < mi:
        issues.append(f'Bab {bn}.intro: minimal {mi} huruf')
    if bn > 0 and ('<ol class="ksl">' not in S.get('ks', '') or alat.text_len(S.get('ks', '')) < 350):
        issues.append(f'Bab {bn}.ks: wajib <ol class="ksl"> ≥ 350 huruf')
    for fk in ('intro', 'ks'):
        check_prosa(S.get(fk, ''), issues, f'Bab {bn}.{fk}', T)
        if '<svg' in S.get(fk, ''):
            issues.append(f'Bab {bn}.{fk}: SVG tidak dipakai di pembuka bab')
    return issues


def check_buku(T):
    f = alat.P('syarah', 'buku.json')
    if not os.path.exists(f):
        return ['syarah/buku.json belum ada']
    S = json.load(open(f, encoding='utf-8'))
    issues = [f'buku.json: field tidak dikenal "{x}"' for x in S if x not in BUKU_FIELDS]
    for fk, mn in BUKU_MIN.items():
        if alat.text_len(S.get(fk, '')) < mn:
            issues.append(f'buku.json.{fk}: minimal {mn} huruf (dapat {alat.text_len(S.get(fk, ""))})')
        check_prosa(S.get(fk, ''), issues, f'buku.{fk}', T)
        check_svgs(S.get(fk, ''), issues, f'buku.{fk}')
    return issues


def check_tokoh_semua(T, hanya_dipakai=False):
    issues = []
    dipakai = set()
    for g in glob.glob(alat.P('syarah', '[0-9][0-9][0-9]', '*.json')) + glob.glob(alat.P('syarah', 'buku.json')):
        dipakai |= set(re.findall(r'data-t=\\?"([^"\\]+)', open(g, encoding='utf-8').read()))
    for k, v in T.items():
        if hanya_dipakai and k not in dipakai:
            continue
        issues += check_tokoh_entri(k, v)
    for k in sorted(dipakai - set(T)):
        issues.append(f'tokoh "{k}" dipakai di syarah tetapi belum ada entrinya')
    return issues


def unit_jilid(j):
    J = alat.jilid()[j - 1]
    return [u['id'] for b, p in alat.pasal_list() if J['dari'] <= b['bn'] <= J['sampai'] for u in p['u']], J


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); sys.exit()
    T = alat.tokoh()
    issues = []
    lengkap = '--lengkap' in a
    if a[0] == 'buku':
        issues = check_buku(T)
    elif a[0] == 'tokoh':
        issues = check_tokoh_semua(T)
    elif a[0] == 'bab' and len(a) > 1:
        issues = check_bab(int(a[1]), T)
    elif a[0] == '--paket' and len(a) > 2:
        pk = json.load(open(alat.P('paket', f'jilid-{a[1]}.json'), encoding='utf-8'))[int(a[2]) - 1]
        for pn in pk['pasal']:
            issues += check_pasal(pn, T, lengkap)
    elif a[0] in ('--jilid', '--semua'):
        jj = [int(a[1])] if a[0] == '--jilid' else list(range(1, len(alat.jilid()) + 1))
        for j in jj:
            ids, J = unit_jilid(j)
            for bn in range(J['dari'], J['sampai'] + 1):
                issues += check_bab(bn, T)
            pns = sorted({alat.units()[x][1]['pn'] for x in ids})
            for pn in pns:
                issues += check_pasal(pn, T, True)
        if a[0] == '--semua' or '1' in a[1:2]:
            issues += check_buku(T)
        issues += check_tokoh_semua(T, hanya_dipakai=True)
    elif re.fullmatch(r'p\d+', a[0]):
        issues = check_pasal(int(a[0][1:]), T, True)
    elif re.fullmatch(r'p\d+[a-z]|m\d+', a[0]):
        issues, _ = check_unit(a[0], T)
        f = alat.berkas(a[0])
        if os.path.exists(f):
            for key in set(re.findall(r'data-t=\\?"([^"\\]+)', open(f, encoding='utf-8').read())):
                if key in T:
                    issues += check_tokoh_entri(key, T[key])
    else:
        print(__doc__); sys.exit(1)
    for e in issues:
        print('  -', e)
    print(f'TOTAL ISSUES: {len(issues)}')
    sys.exit(1 if issues else 0)


if __name__ == '__main__':
    main()
