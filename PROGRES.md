# PROGRES Proyek Syarah *Ummul Barahin*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-26 00:07 WIB · sumber: thahabi + pembanding openiti_

- **Total: 3 / 76 unit** · buku.json: ✓ · tokoh: 32
- Bab 0 (Muqaddimah & Khutbah al-Kitab): 0 / 2 unit · bab.json ✓
- Bab 1 (Hamdalah & Pembagian Hukum): 2 / 3 unit · bab.json ✓
- Bab 2 (Sifat-Sifat Wajib bagi Allah): 1 / 19 unit · bab.json ✓
- Bab 3 (Sifat Mustahil & Ja'iz bagi Allah): 0 / 10 unit · bab.json ✓
- Bab 4 (Dalil-Dalil (Barahin) Ketuhanan): 0 / 9 unit · bab.json ✓
- Bab 5 (Kenabian & Dalil-Dalilnya): 0 / 6 unit · bab.json ✓
- Bab 6 (Kalimat Tauhid & Penutup): 0 / 27 unit · bab.json ✓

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
- **2026-12-25 — Sampel kalibrasi disesuaikan ke pendekatan Ilmu Tauhid / Kalam (siap ditinjau Udox)**:
  - **Hasyiyah ad-Dasuqi menyatu di Penjelasan (`ex`)** (pola *Ithaf* pada `udox14/ihya`), dengan kotak kutipan Arab terverifikasi `<figure class="dalil">` (kecocokan ≥ 90% & halaman ±1 terhadap `sumber/hasyiyah.json` oleh `cek_mutu.py`) dan kotak alur dalil `<div class="hujjah">`.
  - **Bagian tasawuf dihapus & diganti perangkat Ilmu Kalam**: `hs` (masuk `ex`), `cz` (*Cermin Zaman*) → `sb` (**Syubhat & Jawabannya**), `am` (*Pegangan Iman*) → `pp` (**Peta Pendapat & Aliran Kalam**, `.tbl.pp`), `mh` (*Muhasabah Iman*) → `uj` (**Uji Paham Aqidah**, `<details class="uji-q">` interaktif).
  - Bahan bersama & panduan diperbarui (DRAF v0.2): `PANDUAN.md`, `AGENTS.md`, `SVG.md`, `README.md`, `PROMPT-SAMPEL.md`, `template.html`, `style.css`, `cek_mutu.py`, `ambil.py`, `syarah/buku.json`, `syarah/001/bab.json`, `syarah/002/bab.json`, `syarah/tokoh.json` (12 tokoh).
  - Sampel diperbarui: `syarah/001/p2a.json`, `syarah/001/p2b.json`, `syarah/002/p10.json` (total 6 kutipan Arab terverifikasi dari *Hasyiyah ad-Dasuqi* hlm. 38, 40, 45, 51, 89, 92 + 2 SVG) dan koreksi `sumber/koreksi/sampel.json`.
  - Verifikasi lulus: seluruh `cek_mutu.py` (`buku`, `bab 1`, `bab 2`, `tokoh`, `p2a`, `p2b`, `p2`, `p10`) = `TOTAL ISSUES: 0`; `cek_svg.py jilid-1 --foto` = `TOTAL ISSUES: 0`; uji Playwright desktop (1280×900, terang & gelap) dan HP (390×844, terang & gelap) bersih tanpa galat/overflow.
- **Langkah berikutnya**: menunggu tinjauan dan persetujuan Udox atas sampel kalibrasi revisi ini sebelum mengunci `PANDUAN.md` v1.0 dan melanjutkan penulisan penuh seluruh kitab.

## Keputusan Desain
- **Matan + Syarah tampil lengkap dan terpisah**: Matan + terjemah selang-seling dulu, lalu Syarah Imam as-Sanusi + terjemah selang-seling.
- ***Hasyiyah ad-Dasuqi* menyatu di dalam Penjelasan (`ex`)**: menggunakan kotak kutipan Arab terverifikasi `<figure class="dalil">` (mengikuti pola *Ithaf* pada `udox14/ihya`), bukan seksi terpisah.
- **Perangkat khas Ilmu Tauhid & Kalam**: `ik` (Inti Aqidah), `mf` (Istilah Kalam & Mantiq), `ex` (Penjelasan + `.hujjah` + `figure.dalil` Hasyiyah), `pp` (Peta Pendapat & Aliran Kalam), `sb` (Syubhat & Jawabannya), `kr` (Catatan Kritis & Takhrij), `nt` (Miskonsepsi), `uj` (Uji Paham Aqidah).
- **Satu berkas HTML**: `dist/Ummul-Barahin.html` (total matan + syarah ±26.508 kata, nyaman dalam satu berkas).
- **Tema**: Zamrud Teduh (*Teal-Emerald*) + Emas Hangat (terang, gelap, & ikut sistem), kotak berbingkai tipis `1px` seragam tanpa garis lis tebal berwarna di pinggir kotak.

## Acuan Emas
- `syarah/001/p2a.json`, `syarah/001/p2b.json` (Pasal 2: pembagian hukum syar'i, 'adi, 'aqli + 2 kutipan Hasyiyah per bagian + `.hujjah` + `.tbl.pp` + `.syubhat` + SVG matriks 6 cabang + `.uji-q`).
- `syarah/002/p10.json` (Pasal 10: Sifat Wahdaniyyah + pelengkapan matan OpenITI + 2 kutipan Hasyiyah + `.hujjah` + `.tbl.pp` + `.syubhat` + SVG radial 5 penafian + `.uji-q`).

## Catatan Sumber
- **Halaman 31 `thahabi.txt`**: tidak memiliki garis pemisah `-----`; telah ditangani khusus di `sumber/parse.py` (baris 1 = Matan, baris 2+ = Hasyiyah ad-Dasuqi).
- **Penanda `(ص)`/`(ش)` tidak standar yang ditangani di `sumber/parse.py`**:
  - hlm 175: penanda `(ص)` hilang sebelum `وأما برهان وجوب صدقهم`.
  - hlm 221: penanda `(ص)` hilang sebelum `ويؤخذ منه أيضا جواز الأعراض البشرية`.
  - hlm 225: penanda `(ص)` duplikat pada lanjutan matan dari hlm 224.
- **Ekor matan `(ص)` yang disingkat di edisi Thahabi** (lihat `sumber/banding-matan.txt`): saat menulis `mt` untuk pasal `p5`, `p11`, `p13`, `p25`, `p27`, `p28`, `p30`, `p32`, `p39`, `p56`, periksa OpenITI (`python3 ambil.py --oi`) dan lengkapi via `sumber/koreksi/<agen>.json` dengan `"bagian": "mt"`.
