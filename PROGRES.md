# PROGRES Proyek Syarah *Ummul Barahin*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-25 23:23 WIB · sumber: thahabi + pembanding openiti_

- **Total: 3 / 76 unit** · buku.json: ✓ · tokoh: 12
- Bab 0 (Muqaddimah & Khutbah al-Kitab): 0 / 2 unit
- Bab 1 (Hamdalah & Pembagian Hukum): 2 / 3 unit · bab.json ✓
- Bab 2 (Sifat-Sifat Wajib bagi Allah): 1 / 19 unit · bab.json ✓
- Bab 3 (Sifat Mustahil & Ja'iz bagi Allah): 0 / 10 unit
- Bab 4 (Dalil-Dalil (Barahin) Ketuhanan): 0 / 9 unit
- Bab 5 (Kenabian & Dalil-Dalilnya): 0 / 6 unit
- Bab 6 (Kalimat Tauhid & Penutup): 0 / 27 unit

Status per agen:
- (belum ada)
<!-- OTOMATIS:SELESAI -->

## Posisi Terakhir
- **2026-12-25** — Fondasi repo `barahin` selesai disiapkan:
  - Sumber utama diunduh & diekstrak lengkap: *Hasyiyah ad-Dasuqi 'ala Ummil Barahin* (`thahabi.org/book/25846`, 238/238 halaman, arsip `sumber/thahabi-raw.zip`, 236 pemisah syarah/hasyiyah + kasus khusus hlm. 31 ditangani).
  - Pembanding matan lengkap diunduh: OpenITI `0895AbuCabdAllahSanusi.MatnSanusiyya.JK001240-ara1` → `sumber/openiti-matan.txt`.
  - Laporan beda matan otomatis dibuat: `sumber/banding-matan.txt` (60 baris perbedaan; kemiripan 94,73%, mencakup ~10 ekor matan `(ص)` yang disingkat di edisi Thahabi).
  - Parse selesai → `data.json` (Bab 0–6, **56 pasal, 76 unit bahasan, 1.441 kata matan + 25.067 kata syarah**) dan `sumber/hasyiyah.json` (237 hlm, 142.300 kata Hasyiyah ad-Dasuqi terpisah).
  - Perkakas lengkap siap pakai: `alat.py`, `ambil.py`, `cari.py`, `cek_mutu.py`, `gabung.py`, `build.py`, `audit.py`, `cek_svg.py`, `template.html` (tema Zamrud Teduh + Emas, lapisan terpisah Matan / Syarah / Pelengkap Hasyiyah), `style.css`, `fonts/`, `contoh-svg/`, `SVG.md`.
- **2026-12-25 — Sampel kalibrasi selesai, siap ditinjau Udox**:
  - Bahan bersama versi sampel: `syarah/buku.json`, `syarah/001/bab.json`, `syarah/002/bab.json`, `syarah/tokoh.json` (12 tokoh kunci).
  - Koreksi sumber & pelengkapan matan terpotong: `sumber/koreksi/sampel.json` (9 entri untuk `p2a`, `p2b`, `p10`).
  - Pasal sampel: **`p2`** (`syarah/001/p2a.json`, `syarah/001/p2b.json`) dan **`p10`** (`syarah/002/p10.json`), lengkap dengan 2 SVG (`p2b` matriks 6 cabang hukum 'aqli dan `p10` radial 5 penafian Wahdaniyyah).
  - Verifikasi lulus: seluruh `cek_mutu.py` (`buku`, `bab 1`, `bab 2`, `tokoh`, `p2a`, `p2b`, `p2`, `p10`) = `TOTAL ISSUES: 0`; `cek_svg.py jilid-1 --foto` = `TOTAL ISSUES: 0`; pemeriksaan visual Chromium desktop (1280×900, terang & gelap) dan HP (390×844, terang & gelap) pada `dist/Ummul-Barahin.html` bersih tanpa galat/overflow.
- **Langkah berikutnya**: menunggu tinjauan dan persetujuan Udox atas sampel kalibrasi sebelum mengunci `PANDUAN.md` v1.0 dan melanjutkan penulisan penuh seluruh kitab.

## Keputusan Desain
- **Matan + Syarah tampil lengkap dan terpisah**: Matan + terjemah selang-seling dulu, lalu Syarah Imam as-Sanusi + terjemah selang-seling.
- **Hasyiyah ad-Dasuqi** menjadi **pelengkap penjelasan** (`hs`), bukan ditampilkan mentah seluruhnya.
- **Satu berkas HTML**: `dist/Ummul-Barahin.html` (total matan + syarah ±26.508 kata, nyaman dalam satu berkas).
- **Tema**: Zamrud Teduh (*Teal-Emerald*) + Emas Hangat (terang, gelap, & ikut sistem).

## Acuan Emas
- (belum ditetapkan — diisi setelah sampel kalibrasi disetujui Udox)

## Catatan Sumber
- **Halaman 31 `thahabi.txt`**: tidak memiliki garis pemisah `-----`; telah ditangani khusus di `sumber/parse.py` (baris 1 = Matan, baris 2+ = Hasyiyah ad-Dasuqi).
- **Penanda `(ص)`/`(ش)` tidak standar yang ditangani di `sumber/parse.py`**:
  - hlm 175: penanda `(ص)` hilang sebelum `وأما برهان وجوب صدقهم`.
  - hlm 221: penanda `(ص)` hilang sebelum `ويؤخذ منه أيضا جواز الأعراض البشرية`.
  - hlm 225: penanda `(ص)` duplikat pada lanjutan matan dari hlm 224.
- **Ekor matan `(ص)` yang disingkat di edisi Thahabi** (lihat `sumber/banding-matan.txt`): saat menulis `mt` untuk pasal `p5`, `p11`, `p13`, `p25`, `p27`, `p28`, `p30`, `p32`, `p39`, `p56`, periksa OpenITI (`python3 ambil.py --oi`) dan lengkapi via `sumber/koreksi/<agen>.json` dengan `"bagian": "mt"`.
