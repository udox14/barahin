Sampel *Ummul Barahin* sudah **disetujui Udox**. Kerjakan **seluruh kitab sampai kelar** di repo `udox14/barahin` (branch `main`) dengan sub-agen paralel yang tidak saling menunggu (`PANDUAN.md` §6).

## 0. Sekali di awal (orkestrator)
1. Ubah kepala `PANDUAN.md` menjadi **DIKUNCI v1.0** + tanggal; catat berkas acuan emas di `PROGRES.md`. Commit & push.
2. Baca `AGENTS.md`, `PANDUAN.md`, `PROGRES.md`, `SVG.md`, `sumber/banding-matan.txt`, dan acuan emas.

## 1. Tahap 0 — bahan bersama
- Lengkapi `syarah/000/bab.json` s.d. `syarah/006/bab.json` → `python3 cek_mutu.py bab N` = 0.
- Tokoh utama dari `python3 cari.py nama` → `syarah/tokoh.json` → `python3 cek_mutu.py tokoh` = 0.

## 2. Tahap 1 — fan-out paralel
1. `python3 ambil.py --bagi 1 8` (sesuaikan N dengan agen tersedia, mis. 6–10) → `paket/jilid-1.json`. Commit.
2. Perintah untuk tiap agen `pP`:
   > Kamu agen `j1-pP`. Baca `AGENTS.md`, `PANDUAN.md`, `SVG.md`, dan acuan emas di `PROGRES.md`. Kerjakan paket P (`python3 ambil.py --paket 1 P`). Untuk tiap pasal berurutan: `python3 ambil.py pN` dan `python3 ambil.py --hs pN` (plus cek `sumber/banding-matan.txt` bila pasal tercantum) → tulis semua unit → `python3 cek_mutu.py <id>` = 0 → `python3 cek_mutu.py pN` = 0 → perbarui `status/j1-pP.json`. Tokoh baru hanya ke `syarah/tokoh-tambahan/j1-pP.json`; koreksi hanya ke `sumber/koreksi/j1-pP.json`. Jangan menjalankan `gabung.py`, `build.py`, atau `cek_svg.py`.

## 3. Tahap 2 — audit & build akhir
1. `python3 gabung.py` → `python3 cek_mutu.py --semua` = 0 → `python3 build.py` (0 GALAT, < 10 MB).
2. `python3 audit.py 1` → auditor memeriksa sampel di `audit/jilid-1.md`.
3. `python3 cek_svg.py jilid-1 --foto` → tinjau foto terang & gelap.
4. Perbarui `PROGRES.md` (status **TUNTAS 100%** + statistik), commit & push.
