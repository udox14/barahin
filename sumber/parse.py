#!/usr/bin/env python3
"""Bangun data.json (kerangka Matan + Syarah) dan sumber/hasyiyah.json (Hasyiyah ad-Dasuqi)
dari sumber/thahabi.txt (238 halaman, edisi Mathba'ah 'Isa al-Babi al-Halabi).

  python3 sumber/parse.py

Kerangka kitab (Bab 0–6):
  Bab 0: Muqaddimah / Khutbah al-Kitab (hlm 2–24; hanya syarah/khutbah Imam as-Sanusi: m1, m2, …)
  Bab 1: Hamdalah & Pembagian Hukum (hlm 25–50)
  Bab 2: Sifat-Sifat Wajib bagi Allah (hlm 51–119)
  Bab 3: Sifat-Sifat Mustahil & Ja'iz bagi Allah (hlm 120–146)
  Bab 4: Dalil-Dalil (Barahin) Ketuhanan (hlm 147–172)
  Bab 5: Kenabian / an-Nubuwwat (hlm 173–189)
  Bab 6: Kalimat Tauhid, Empat Fashl & Khatimah (hlm 190–238)

Setiap pasangan (ص) Matan + (ش) Syarah menjadi satu pasal (p1, p2, …).
Bila Syarah dalam satu pasal sangat panjang (> PECAH_SYARAH kata), bagian syarah dipecah
di batas paragraf menjadi pNa, pNb, … — Matan utuh berada di bagian pertama (pNa),
atau dipasangkan sesuai konteks.
Hasyiyah ad-Dasuqi disimpan terpisah di sumber/hasyiyah.json per nomor halaman
(agar data.json & HTML tetap ringan, sementara agen dapat memanggilnya lewat ambil.py / cari.py).

Laporan pemecahan: sumber/laporan-parse.txt
"""
import json, os, re

D = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(D)

DIAC = re.compile(r'[ؐ-ًؚ-ٰٟۖ-ۭـ]')
PECAH_SYARAH = 900      # pecah syarah menjadi beberapa unit bila > angka kata ini
PECAH_PARA = 780        # pecah satu paragraf raksasa bila > angka kata ini
TARGET_SYARAH = 550     # sasaran kata per unit syarah saat dipecah
TARGET_MUQ = 520        # sasaran kata per unit Muqaddimah (m1, m2, …)

BAB_DEF = [
    (0, 2,   24,  'خُطْبَةُ الْكِتَابِ', 'Muqaddimah & Khutbah al-Kitab', 'ترجمة الإمام السنوسي وأهم ما يشتغل به العاقل'),
    (1, 25,  50,  'الْحَمْدُ وَأَقْسَامُ الْحُكْمِ', 'Hamdalah & Pembagian Hukum', 'الحكم الشرعي والعادي والعقلي'),
    (2, 51,  119, 'الصِّفَاتُ الْوَاجِبَةُ لِلَّهِ', 'Sifat-Sifat Wajib bagi Allah', 'النفسية والسلبية والمعاني والمعنوية'),
    (3, 120, 146, 'الْمُسْتَحِيلُ وَالْجَائِزُ لِلَّهِ', 'Sifat Mustahil & Ja\'iz bagi Allah', 'أضداد العشرين وجواز فعل كل ممكن أو تركه'),
    (4, 147, 172, 'بَرَاهِينُ الْإِلٰهِيَّاتِ', 'Dalil-Dalil (Barahin) Ketuhanan', 'الأدلة العقلية والنقلية على صفات الله'),
    (5, 173, 189, 'النُّبُوَّاتُ وَبَرَاهِينُهَا', 'Kenabian & Dalil-Dalilnya', 'ما يجب ويستحيل ويجوز في حق الرسل'),
    (6, 190, 238, 'كَلِمَةُ التَّوْحِيدِ وَالْفُصُولُ', 'Kalimat Tauhid & Penutup', 'لا إله إلا الله محمد رسول الله والفصول الأربعة والخاتمة'),
]


def nw(w):
    w = DIAC.sub('', w)
    w = re.sub('[أإآٱ]', 'ا', w)
    return w.replace('ى', 'ي').replace('ة', 'ه')


def kata(t):
    return len(re.findall(r'[ء-ي]+', t))


def tanpa_h(t):
    return len(DIAC.sub('', t or ''))


def bab_dari_hlm(p):
    for bn, d, s, *_ in BAB_DEF:
        if d <= p <= s:
            return bn
    return 6


def rentang(pgs):
    nums = sorted({int(x) for p in pgs if p for x in str(p).split('–') if x.isdigit()})
    if not nums:
        return ''
    return str(nums[0]) if nums[0] == nums[-1] else f'{nums[0]}–{nums[-1]}'


def muat_halaman(f):
    """Kembalikan {hlm: (baris_atas, baris_hasyiyah)}."""
    raw = {}
    cur = None
    for l in open(f, encoding='utf-8').read().splitlines():
        if l.startswith('@@HLM '):
            cur = int(l.split()[1])
            raw[cur] = []
        elif cur is not None:
            raw[cur].append(l)

    out = {}
    for p in sorted(raw):
        if p == 1:
            continue  # halaman identitas cetakan
        ls = raw[p]
        if p == 31:
            # Kasus khusus di thahabi.txt: garis pemisah halaman 31 hilang
            top, bot = ls[:1], ls[1:]
        elif '-----' in ls:
            i = ls.index('-----')
            top, bot = ls[:i], ls[i + 1:]
        else:
            top, bot = ls, []
        # Buang label '[حاشية الدسوقي]' di awal bagian bawah
        if bot and bot[0].strip() == '[حاشية الدسوقي]':
            bot = bot[1:]
        out[p] = (top, bot)
    return out


def bersihkan_penanda_khusus(p, l):
    """Tambahkan/hapus penanda (ص) yang jelas-jelas hilang atau dobel di edisi sumber."""
    if p == 175 and '(ص)' not in l:
        tgt = 'وأما برهان وجوب صدقهم عليهم الصلاة والسلام فلأنهم لو لم يصدقوا'
        if tgt in l:
            l = l.replace(tgt, '(ص) ' + tgt, 1)
    if p == 221 and l.startswith('ويؤخذ منه أيضا جواز الأعراض البشرية'):
        l = '(ص) ' + l
    if p == 225 and l.startswith('(ص) حتى تمتزج مع معناها بلحمه ودمه'):
        l = l[4:].lstrip()
    return l


def is_judul_editorial(l):
    s = l.strip()
    if s.startswith('[') and s.endswith(']') and len(s) <= 100:
        return True
    if s in ('بيان الحكم وتقسيمه', 'بيان الحكم الشرعي وتقسيمه'):
        return True
    return False


def urai_top(pages):
    """Urai seluruh teks bagian atas menjadi (muq_paras, pasal_list).
    muq_paras: [(pg, teks)] sebelum (ص) pertama (hlm 2–24).
    pasal_list: [{'hlm_awal', 'mt': [(pg, teks)], 'sr': [(pg, teks)], 'judul_ar': str}]
    """
    muq = []
    pasal = []
    mode = 'muq'   # 'muq' | 'mt' | 'sr'
    cur_judul = ''
    mulai_pasal = False

    def pastikan_pasal(p):
        pasal.append({'judul_ar': cur_judul, 'mt': [], 'sr': [], 'pgs': set()})
        pasal[-1]['pgs'].add(p)

    def tambah(target, p, t, sambung=False):
        t = re.sub(r'\s+', ' ', t).strip()
        if not t:
            return
        if sambung and target:
            target[-1] = (target[-1][0], target[-1][1].rstrip() + ' ' + t)
            if p not in str(target[-1][0]).split('–'):
                nums = [int(x) for x in str(target[-1][0]).split('–') if x.isdigit()] + [p]
                target[-1] = (f'{min(nums)}–{max(nums)}' if min(nums) != max(nums) else str(nums[0]), target[-1][1])
        else:
            target.append((str(p), t))

    for p in sorted(pages):
        top, _ = pages[p]
        baru_hlm = True
        for raw_l in top:
            l = bersihkan_penanda_khusus(p, raw_l.strip())
            if not l:
                continue
            if is_judul_editorial(l):
                cur_judul = l.strip('[] ')
                baru_hlm = False
                continue

            # Pecah baris berdasarkan token (ص) dan (ش)
            parts = re.split(r'(\(\s*[صش]\s*\))', l)
            # Flag bila baris pertama halaman ini lanjutan paragraf sebelumnya
            lanjut_hlm = baru_hlm
            baru_hlm = False
            for idx, part in enumerate(parts):
                tok = part.strip()
                if not tok:
                    continue
                if re.fullmatch(r'\(\s*ص\s*\)', tok):
                    mulai_pasal = True
                    mode = 'mt'
                    # Bila pasal terakhir masih belum punya syarah dan baru mulai mt di p225? sudah dibersihkan
                    pastikan_pasal(p)
                    lanjut_hlm = False
                    continue
                if re.fullmatch(r'\(\s*ش\s*\)', tok):
                    mulai_pasal = True
                    mode = 'sr'
                    if not pasal:
                        pastikan_pasal(p)
                    pasal[-1]['pgs'].add(p)
                    lanjut_hlm = False
                    continue
                # Teks biasa
                if not mulai_pasal:
                    sambung = (lanjut_hlm and bool(muq) and not re.search(r'[.؟!:]$', muq[-1][1].rstrip()))
                    tambah(muq, p, tok, sambung=sambung)
                elif mode == 'mt':
                    # Lanjutan matan di paragraf/halaman baru sebelum (ش)
                    sambung = bool(pasal[-1]['mt']) and (
                        lanjut_hlm or idx == 0
                    ) and not re.search(r'[.؟!]$', pasal[-1]['mt'][-1][1].rstrip())
                    tambah(pasal[-1]['mt'], p, tok, sambung=sambung)
                    pasal[-1]['pgs'].add(p)
                else:
                    sambung = (lanjut_hlm and bool(pasal[-1]['sr'])
                               and not re.search(r'[.؟!:]$', pasal[-1]['sr'][-1][1].rstrip()))
                    tambah(pasal[-1]['sr'], p, tok, sambung=sambung)
                    pasal[-1]['pgs'].add(p)
                lanjut_hlm = False

    return muq, pasal


def pecah_blok(paras, target, ambang_pecah):
    """Pecah daftar [(pg, teks)] menjadi kelompok paragraf seimbang bila total kata > ambang_pecah."""
    if not paras:
        return [[]]
    # Pecah dulu paragraf tunggal yang terlalu panjang
    blok = []
    for pg, t in paras:
        if kata(t) > PECAH_PARA:
            bag_s = [x for x in re.split(r'(?<=[.؟!])\s+', t) if x.strip()]
            if len(bag_s) == 1 or max(kata(x) for x in bag_s) > PECAH_PARA:
                bag_s = [x for x in re.split(r'(?<=[.؟!،؛])\s+', t) if x.strip()]
            buf = ''
            for s in bag_s:
                if buf and kata(buf) + kata(s) > target:
                    blok.append((pg, buf.strip()))
                    buf = ''
                buf = (buf + ' ' + s).strip()
            if buf:
                blok.append((pg, buf))
        else:
            blok.append((pg, t))
    total = sum(kata(t) for _, t in blok)
    if total <= ambang_pecah:
        return [blok]
    n = max(2, round(total / target))
    sasaran = total / n
    bag, cur, jml = [], [], 0
    for pg, t in blok:
        k = kata(t)
        if (cur and not cur[-1][1].rstrip().endswith((':', '：'))
                and jml + k / 2 > sasaran and len(bag) < n - 1):
            bag.append(cur)
            cur, jml = [], 0
        cur.append((pg, t))
        jml += k
    if cur:
        bag.append(cur)
    if len(bag) > 1 and sum(kata(t) for _, t in bag[-1]) < target * 0.30:
        bag[-2].extend(bag.pop())
    return bag


def ringkas_judul(mt_text, fallback=''):
    t = re.sub(r'\s+', ' ', mt_text).strip(' ()،.:-')
    if fallback:
        return fallback
    w = t.split()
    return ' '.join(w[:10]).rstrip('،.: ') + (' …' if len(w) > 10 else '')


def main():
    f = os.path.join(D, 'thahabi.txt')
    if not os.path.exists(f):
        raise SystemExit('sumber/thahabi.txt belum ada — jalankan: python3 sumber/ambil_thahabi.py')
    pages = muat_halaman(f)

    # 1. Simpan Hasyiyah ad-Dasuqi per halaman
    hasyiyah = {}
    for p, (_, bot) in sorted(pages.items()):
        if bot:
            hasyiyah[str(p)] = '\n'.join(bot)
    hs_path = os.path.join(D, 'hasyiyah.json')
    json.dump({'sumber': 'thahabi:25846', 'judul': 'حاشية الدسوقي على أم البراهين (ط الحلبي)', 'hlm': hasyiyah},
              open(hs_path, 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

    # 2. Urai Muqaddimah + 28+ pasangan (ص) Matan & (ش) Syarah
    muq, pasal_list = urai_top(pages)

    BAB = [{'bn': bn, 'ar': ar, 'id': bid, 'sub': sub, 'ps': []}
           for bn, _, _, ar, bid, sub in BAB_DEF]
    BB = {b['bn']: b for b in BAB}

    # Muqaddimah (Bab 0)
    muq_bag = pecah_blok(muq, TARGET_MUQ, 650)
    m_ps = {'pn': 0, 'ar': 'خطبة الإمام السنوسي', 'u': []}
    for i, bag in enumerate(muq_bag, 1):
        sr_txt = '\n'.join(t for _, t in bag)
        pg = rentang([p for p, _ in bag])
        m_ps['u'].append({
            'id': f'm{i}', 'pn': 0, 'bag': i if len(muq_bag) > 1 else 0,
            'bagn': len(muq_bag) if len(muq_bag) > 1 else 0,
            'mt': '', 'sr': sr_txt,
            'kata_mt': 0, 'kata_sr': kata(sr_txt),
            'len_mt': 0, 'len_sr': tanpa_h(sr_txt),
            'kata': kata(sr_txt), 'len': tanpa_h(sr_txt),
            'pg': pg,
        })
    BB[0]['ps'].append(m_ps)

    # Pasal 1..N (Matan + Syarah Imam as-Sanusi)
    lap = [
        'SUMBER: thahabi (kitab 25846, Mathba\'ah \'Isa al-Babi al-Halabi, 238 hlm)',
        'PEMBANDING MATAN: openiti (0895AbuCabdAllahSanusi.MatnSanusiyya.JK001240-ara1)',
        f'Total pasangan (ص)+(ش): {len(pasal_list)}',
        f'Hasyiyah ad-Dasuqi: {len(hasyiyah)} halaman · {sum(kata(v) for v in hasyiyah.values())} kata -> sumber/hasyiyah.json',
        '',
    ]

    for no, ps in enumerate(pasal_list, 1):
        hlm_awal = min(ps['pgs'])
        bn = bab_dari_hlm(hlm_awal)
        mt_txt = '\n'.join(t for _, t in ps['mt']).strip()
        sr_bag = pecah_blok(ps['sr'], TARGET_SYARAH, PECAH_SYARAH)
        # Khusus pasal terakhir (Fashl 1–4 + Khatimah pada hlm 225–238): biarkan pecah otomatis
        n = len(sr_bag)
        jdl = ringkas_judul(mt_txt, '')
        entry = {'pn': no, 'ar': jdl, 'u': []}
        for i, bag in enumerate(sr_bag, 1):
            uid = f'p{no}' + (chr(96 + i) if n > 1 else '')
            sr_txt = '\n'.join(t for _, t in bag).strip()
            mt_u = mt_txt if i == 1 else ''
            pgs_u = ([p for p, _ in ps['mt']] if i == 1 else []) + [p for p, _ in bag]
            pg = rentang(pgs_u)
            k_mt, k_sr = kata(mt_u), kata(sr_txt)
            l_mt, l_sr = tanpa_h(mt_u), tanpa_h(sr_txt)
            entry['u'].append({
                'id': uid, 'pn': no,
                'bag': i if n > 1 else 0,
                'bagn': n if n > 1 else 0,
                'mt': mt_u, 'sr': sr_txt,
                'kata_mt': k_mt, 'kata_sr': k_sr,
                'len_mt': l_mt, 'len_sr': l_sr,
                'kata': k_mt + k_sr, 'len': l_mt + l_sr,
                'pg': pg,
            })
        BB[bn]['ps'].append(entry)
        tot_mt = kata(mt_txt)
        tot_sr = sum(kata(t) for _, t in ps['sr'])
        lap.append(f"B{bn} P{no:2d} (hlm {rentang(ps['pgs']):7s}) · mt {tot_mt:3d} kata · sr {tot_sr:4d} kata · {n} bag · {jdl[:55]}")

    out = {
        'SUMBER': 'thahabi',
        'PEMBANDING': 'openiti',
        'SUMBER_DETAIL': "Hasyiyah ad-Dasuqi 'ala Ummil Barahin (Mathba'ah 'Isa al-Babi al-Halabi, thahabi.org/book/25846)",
        'BAB': BAB,
    }
    json.dump(out, open(os.path.join(ROOT, 'data.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)

    # Ringkasan
    np = sum(len(b['ps']) for b in BAB if b['bn'] > 0)
    nu = sum(len(p['u']) for b in BAB for p in b['ps'])
    tot_mt = sum(u['kata_mt'] for b in BAB for p in b['ps'] for u in p['u'])
    tot_sr = sum(u['kata_sr'] for b in BAB for p in b['ps'] for u in p['u'])
    ringkas = [
        f'Bab: {len(BAB) - 1} (+ Muqaddimah) · pasal: {np} · unit bahasan: {nu}',
        f'Total kata Matan: {tot_mt} · Syarah: {tot_sr} · Jumlah (tampil penuh): {tot_mt + tot_sr}',
    ]
    for b in BAB:
        u_list = [u for p in b['ps'] for u in p['u']]
        ringkas.append(f"  Bab {b['bn']}: {len(b['ps']) if b['bn'] else '-':>2} pasal · {len(u_list):>2} unit · "
                       f"mt {sum(u['kata_mt'] for u in u_list):4d} · sr {sum(u['kata_sr'] for u in u_list):5d} kata · {b['id']}")
    open(os.path.join(D, 'laporan-parse.txt'), 'w', encoding='utf-8').write('\n'.join(ringkas + [''] + lap) + '\n')
    print('\n'.join(ringkas))
    print(f'Tulis data.json, sumber/hasyiyah.json, sumber/laporan-parse.txt')


if __name__ == '__main__':
    main()
