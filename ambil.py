#!/usr/bin/env python3
"""Bahan kerja Syarah *Ummul Barahin* tanpa membaca data.json / sumber utuh.

  python3 ambil.py --daftar              -> semua bab & pasal beserta status (✓ = berkas ada)
  python3 ambil.py 2                     -> peta Bab 2: daftar pasal, unit, jumlah kata mt & sr, halaman
  python3 ambil.py p10                   -> SATU PASAL utuh: semua bagiannya + Matan & Syarah lengkap
  python3 ambil.py p43a                  -> satu unit: Matan + Syarah + saran potongan Arab bernomor
  python3 ambil.py m1                    -> Muqaddimah bagian 1
  python3 ambil.py --hs p10              -> tampilkan Hasyiyah ad-Dasuqi pada halaman pasal/unit p10 (bahan pelengkap)
  python3 ambil.py --oi                  -> tampilkan Matan Ummul Barahin lengkap dari OpenITI (pembanding)
  python3 ambil.py --bagi 1 8            -> bagi pasal Jilid 1 ke 8 paket seimbang -> paket/jilid-1.json
  python3 ambil.py --paket 1 3           -> isi & status paket 3 Jilid 1

Id: pN = pasal ke-N (pasangan (ص) Matan + (ش) Syarah); pNa, pNb, … = bagian bila syarah panjang;
    mN = Muqaddimah / Khutbah al-Kitab bagian N.
"""
import glob, json, os, re, signal, sys
if hasattr(signal, 'SIGPIPE'):
    signal.signal(signal.SIGPIPE, signal.SIG_DFL)
import alat


def selesai():
    return {os.path.basename(f)[:-5] for f in glob.glob(alat.P('syarah', '[0-9][0-9][0-9]', '*.json'))
            if os.path.basename(f) != 'bab.json'}


def daftar():
    S = selesai()
    tu = td = 0
    for b in alat.bab():
        bj = '✓bab' if os.path.exists(alat.P('syarah', f"{b['bn']:03d}", 'bab.json')) else '    '
        print(f"\n=== Bab {b['bn']} · {b['id']} ({b['ar']}) {bj}")
        for p in b['ps']:
            n = len(p['u'])
            d = sum(1 for u in p['u'] if u['id'] in S)
            tu += n; td += d
            kmt = sum(u['kata_mt'] for u in p['u'])
            ksr = sum(u['kata_sr'] for u in p['u'])
            nama = 'Muqaddimah' if p['pn'] == 0 else f"p{p['pn']}"
            print(f"  {nama:>10} {d}/{n} bag · mt {kmt:3d} · sr {ksr:4d} kata · {p['ar'][:58]}")
    print(f'\nTOTAL: {td} / {tu} unit selesai')


def peta_bab(bn):
    B = alat.bab()
    if bn < 0 or bn >= len(B):
        sys.exit(f'Bab {bn} tidak ada')
    b = B[bn]; S = selesai()
    print(f"Bab {bn} · {b['id']} ({b['ar']}) · bab.json: {'ADA' if os.path.exists(alat.P('syarah', f'{bn:03d}', 'bab.json')) else 'belum'}")
    for p in b['ps']:
        print(f"\n  Pasal {p['pn']}: {p['ar']}")
        for u in p['u']:
            print(f"    {'✓' if u['id'] in S else '·'} {u['id']:6s} mt {u['kata_mt']:3d} · sr {u['kata_sr']:4d} kata · hlm {u['pg']}")


def potongan(mt, sasaran=35):
    """Saran potongan Arab: per kalimat, digabung sampai ±sasaran kata. Agen boleh mengubah batasnya."""
    out = []
    for para in mt.split('\n'):
        if not para.strip():
            continue
        buf = ''
        for s in re.split(r'(?<=[.؟!:])\s+', para):
            if buf and len(alat.words(buf)) + len(alat.words(s)) > sasaran:
                out.append(buf.strip()); buf = ''
            buf += ' ' + s
        if buf.strip():
            out.append(buf.strip())
    return out


def tampil_unit(uid, saran=True):
    U = alat.units()
    if uid not in U:
        sys.exit(f'Unit {uid} tidak ada.')
    b, p, u = U[uid]
    print(f"=== {uid} · {alat.label(u)} · Bab {b['bn']} ({b['id']}) · mt {u['kata_mt']} kata · sr {u['kata_sr']} kata · hlm {u['pg']} ===")
    if u.get('bagn'):
        print('Bagian pasal ini: ' + ' · '.join(x['id'] for x in p['u'])
              + ('  (bagian pertama: wajib ik bila bukan muqaddimah)' if u['bag'] == 1 else '')
              + ('  (bagian terakhir: wajib nt & uj)' if u['bag'] == u['bagn'] else ''))
    if u['mt']:
        print('\n--- MATAN (ص) — untuk field mt ---')
        print(u['mt'].replace('\n', '\n\n'))
        if saran:
            print('\n  [Saran potongan mt]')
            for i, x in enumerate(potongan(u['mt'], 32), 1):
                print(f'  [{i}] {x}')
    print('\n--- SYARAH IMAM AS-SANUSI (ش) — untuk field sr ---')
    print(u['sr'].replace('\n', '\n\n'))
    if saran:
        print('\n  [Saran potongan sr]')
        for i, x in enumerate(potongan(u['sr'], 40), 1):
            print(f'  [{i}] {x}')
    print(f'\n(Bahan Hasyiyah ad-Dasuqi untuk diintegrasikan di ex, hlm {u["pg"]}: python3 ambil.py --hs {uid})')


def tampil_pasal(pn):
    b, p = alat.pasal(pn)
    if not p:
        sys.exit(f'Pasal {pn} tidak ada.')
    S = selesai()
    print(f"### PASAL {pn} · Bab {b['bn']} · {p['ar']}")
    print('Unit: ' + ' · '.join(f"{u['id']}{'✓' if u['id'] in S else ''} (mt {u['kata_mt']}, sr {u['kata_sr']})" for u in p['u']))
    print('Kerjakan semua unit pasal ini berurutan oleh agen yang sama.\n')
    for u in p['u']:
        tampil_unit(u['id'], saran=len(p['u']) == 1)
        print()


def tampil_hs(target):
    ids = []
    if re.fullmatch(r'p\d+', target):
        _, p = alat.pasal(int(target[1:]))
        if not p:
            sys.exit(f'Pasal {target} tidak ada.')
        ids = [u['id'] for u in p['u']]
    elif target in alat.units():
        ids = [target]
    else:
        sys.exit(f'Target {target} tidak ada.')
    pgs = sorted({pg for uid in ids for pg in alat.pg_nums(alat.units()[uid][2].get('pg', ''))})
    H = alat.hasyiyah()
    print(f'### HASYIYAH AD-DASUQI untuk {target} (hlm {pgs[0]}–{pgs[-1] if pgs else ""}) — PELENGKAP PENJELASAN SAJA ###\n')
    for pg in pgs:
        if str(pg) in H:
            print(f'--- hlm {pg} ---')
            print(H[str(pg)].replace('\n', '\n\n'))
            print()


def bagi(j, n):
    J = alat.jilid()[j - 1]
    PS = [(b, p) for b, p in alat.pasal_list() if J['dari'] <= b['bn'] <= J['sampai']]
    beban = lambda p: sum(u['kata'] for u in p['u']) + 220 * len(p['u'])
    urut = sorted(PS, key=lambda x: -beban(x[1]))
    pk = [{'paket': i + 1, 'pasal': [], 'unit': [], 'beban': 0} for i in range(n)]
    for b, p in urut:
        x = min(pk, key=lambda z: z['beban'])
        x['pasal'].append(p['pn']); x['unit'].extend(u['id'] for u in p['u']); x['beban'] += beban(p)
    for x in pk:
        x['pasal'].sort()
        s = set(x['unit'])
        x['unit'] = [u for u in alat.order() if u in s]
    os.makedirs(alat.P('paket'), exist_ok=True)
    f = alat.P('paket', f'jilid-{j}.json')
    json.dump(pk, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for x in pk:
        ps = ', '.join('Muqaddimah' if z == 0 else f'p{z}' for z in x['pasal'])
        print(f"Paket {x['paket']:2d}: {len(x['unit']):2d} unit · beban {x['beban']:5d} · {ps}")
    print(f'tulis {os.path.relpath(f, alat.ROOT)}')


def paket(j, i):
    f = alat.P('paket', f'jilid-{j}.json')
    if not os.path.exists(f):
        sys.exit(f'Belum ada paket Jilid {j}: python3 ambil.py --bagi {j} N')
    x = json.load(open(f, encoding='utf-8'))[i - 1]
    S = selesai()
    ps = ', '.join('Muqaddimah' if z == 0 else f'p{z}' for z in x['pasal'])
    print(f"Paket {i} Jilid {j}: pasal {ps}")
    print(f"Selesai {sum(1 for u in x['unit'] if u in S)} / {len(x['unit'])}: " + ' '.join(u + ('✓' if u in S else '') for u in x['unit']))


def main():
    a = sys.argv[1:]
    if not a:
        print(__doc__); return
    if a[0] == '--daftar':
        daftar()
    elif a[0] == '--hs' and len(a) == 2:
        tampil_hs(a[1])
    elif a[0] == '--oi':
        print(alat.openiti_matan())
    elif a[0] == '--bagi' and len(a) == 3:
        bagi(int(a[1]), int(a[2]))
    elif a[0] == '--paket' and len(a) == 3:
        paket(int(a[1]), int(a[2]))
    elif a[0].isdigit():
        peta_bab(int(a[0]))
    elif re.fullmatch(r'p\d+', a[0]):
        tampil_pasal(int(a[0][1:]))
    elif re.fullmatch(r'p\d+[a-z]|m\d+', a[0]):
        tampil_unit(a[0])
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
