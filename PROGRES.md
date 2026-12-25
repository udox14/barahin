# PROGRES Proyek Syarah *Ummul Barahin*

## Ringkasan Otomatis
<!-- OTOMATIS:MULAI -->
_Diperbarui build.py, 2026-12-26 05:17 WIB · sumber: thahabi + pembanding openiti_

- **Total: 76 / 76 unit** · buku.json: ✓ · tokoh: 75
- Bab 0 (Muqaddimah & Khutbah al-Kitab): 2 / 2 unit · bab.json ✓
- Bab 1 (Hamdalah & Pembagian Hukum): 3 / 3 unit · bab.json ✓
- Bab 2 (Sifat-Sifat Wajib bagi Allah): 19 / 19 unit · bab.json ✓
- Bab 3 (Sifat Mustahil & Ja'iz bagi Allah): 10 / 10 unit · bab.json ✓
- Bab 4 (Dalil-Dalil (Barahin) Ketuhanan): 9 / 9 unit · bab.json ✓
- Bab 5 (Kenabian & Dalil-Dalilnya): 6 / 6 unit · bab.json ✓
- Bab 6 (Kalimat Tauhid & Penutup): 27 / 27 unit · bab.json ✓

Status per agen:
- `j1-p1`: 9 unit selesai · catatan: Paket 1 selesai (9 unit), lulus cek_mutu 0 issues.
- `j1-p2`: 9 unit selesai · catatan: Seluruh 9 unit Paket 2 (p43a-p43f, p44, p51, p52) selesai; 6 kutipan Arab verbatim Hasyiyah ad-Dasuqi terverifikasi di p44/p51/p52, 1 SVG diagram cermin dua por
- `j1-p3`: 10 unit selesai · catatan: Paket 3 selesai (10 unit), lulus cek_mutu 0 issues.
- `j1-p4`: 7 unit selesai · catatan: Tujuh unit sisa Paket 4 selesai (p2a dan p2b tidak disentuh): 15 kutipan Arab verbatim Hasyiyah ad-Dasuqi terverifikasi, 1 SVG matriks 4 golongan wujud di p9, 1
- `j1-p5`: 10 unit selesai · catatan: Paket 5 selesai (10 unit), lulus cek_mutu 0 issues.
- `j1-p6`: 9 unit selesai · catatan: Tiga unit sisa Paket 6 (p45, p49, p55) selesai ditulis dan terverifikasi lulus cek_mutu.py TOTAL ISSUES: 0 (p10 dan p42b tidak disentuh): 6 kutipan Arab verbati
- `j1-p7`: 10 unit selesai · catatan: Paket 7 selesai (10 unit), lulus cek_mutu 0 issues.
- `j1-p8`: 9 unit selesai · catatan: Paket 8 selesai (9 unit), lulus cek_mutu 0 issues.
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
- **2026-12-26 — TUNTAS 100% (76 / 76 unit bahasan, Bab 0–6, 56 pasal)**:
  - Seluruh 76 unit bahasan (8 paket kerja `j1-p1`–`j1-p8` + 3 unit sampel Acuan Emas `p2a`, `p2b`, `p10`) serta seluruh pengantar Bab 0–6 (`syarah/000/bab.json`–`syarah/006/bab.json`) selesai ditulis dan digabungkan.
  - **Cakupan isi**: **137 kutipan Arab verbatim** *Hasyiyah ad-Dasuqi* terverifikasi (`<figure class="dalil">`), **74 alur dalil** (`.hujjah`), **68 Peta Pendapat & Aliran Kalam** (`pp`), **74 Syubhat & Jawabannya** (`sb`), **56 Uji Paham Aqidah & Miskonsepsi** (`uj` & `nt`), **15 diagram SVG**, **75 entri tokoh** unik di `syarah/tokoh.json`, dan **210 koreksi sumber** terdokumentasi di `sumber/koreksi/` (9 berkas).
  - **Perbaikan visual**: seluruh garis lis tebal berwarna di pinggir kotak pada `style.css` telah dihilangkan dan diganti bingkai `1px` seragam (`border-radius: 12px`).
  - **Seluruh gerbang mutu lulus bersih**:
    - `python3 cek_mutu.py --semua` → `TOTAL ISSUES: 0`
    - `python3 cek_mutu.py tokoh` → `TOTAL ISSUES: 0`
    - `python3 cek_svg.py jilid-1 --foto` → `SVG diuji: 15`, `TOTAL ISSUES: 0` (termasuk polesan akhir `p56e` dan pemeriksaan visual tangkapan layar)
    - `python3 build.py` → `0 GALAT`, menghasilkan `dist/Ummul-Barahin.html` (**2,30 MB**)
    - `python3 audit.py 1` → laporan tersimpan di `audit/jilid-1.md` (seluruh `kr` hadits telah ditinjau jujur & akurat)
    - Uji visual Playwright lintas 18 rute (desktop `1280×900` & ponsel `390×844`, tema terang & gelap) → `0` galat konsol, `0` overflow horizontal, `0` lis tebal.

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
