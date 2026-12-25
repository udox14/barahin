# PANDUAN Syarah *Ummul Barahin*

> **Status: DRAF v0.2 (2026-12-25)** — disesuaikan penuh ke pendekatan Ilmu Tauhid / Ilmu Kalam dengan nukilan *Hasyiyah ad-Dasuqi* terintegrasi di Penjelasan (`ex`, pola *Ithaf* di `udox14/ihya`); menunggu sampel kalibrasi disetujui Udox sebelum dikunci menjadi v1.0.

## 1. Tujuan & Watak Kitab

Buku digital *Ummul Barahin* (*al-'Aqidah as-Sanusiyyah ash-Shughra*) dan *Syarah*-nya karya al-Imam Abu 'Abdillah Muhammad bin Yusuf as-Sanusi al-Hasani (w. 895 H) untuk pembaca web Maktabah (Kitabuna), dengan susunan khas **Ilmu Tauhid & Ilmu Kalam**:
1. **Matan *Ummul Barahin* (`mt`) & Terjemah** — tampil lengkap, dipotong per batas makna dan dipasangkan selang-seling Arab–Indonesia.
2. **Syarah Imam as-Sanusi (`sr`) & Terjemah** — tampil lengkap tepat di bawah matan, dipotong per batas makna dan dipasangkan selang-seling Arab–Indonesia.
3. **Penjelasan (`ex`) yang memadukan *Hasyiyah ad-Dasuqi*** — bedah definisi per *qaid*, alur dalil akal/naql dalam kotak `<div class="hujjah">`, serta intisari dan **kutipan Arab terverifikasi** dari *Hasyiyah* Syaikh Muhammad bin Ahmad bin 'Arafah ad-Dasuqi (w. 1230 H) dalam kotak `<figure class="dalil">` (mengikuti pola *Ithaf* pada seri *Ihya'*).
4. **Perangkat Ilmu Kalam lengkap**: Inti Aqidah (`ik`), Istilah Kalam & Mantiq (`mf`), Peta Pendapat & Aliran Kalam (`pp`), Syubhat & Jawabannya (`sb`), Catatan Kritis & Takhrij (`kr`), Miskonsepsi & Pelurusannya (`nt`), serta Uji Paham Aqidah (`uj`).

Watak kitab: **kitab dasar aqidah Ahlussunnah wal Jama'ah (Asy'ariyyah)** yang merangkai hukum akal (*wajib, mustahil, ja'iz*), dua puluh sifat Allah beserta dalil aqli & naqlinya, sifat para Rasul beserta dalilnya, dan penyimpulan seluruh aqidah ke dalam dua kalimat syahadat.

## 2. Sumber Teks

- **Utama (`data.json` & `sumber/hasyiyah.json`)**: edisi digital *Hasyiyah ad-Dasuqi 'ala Ummil Barahin* (Mathba'ah 'Isa al-Babi al-Halabi, 238 hlm., `thahabi.org/book/25846`), diunduh dengan `sumber/ambil_thahabi.py` → `sumber/thahabi.txt` (arsip mentah: `sumber/thahabi-raw.zip`).
  - Bagian atas (`Matan + Syarah Imam as-Sanusi`, ±26.508 kata) diparse menjadi `data.json`.
  - Bagian bawah (`Hasyiyah ad-Dasuqi`, ±142.300 kata, 237 hlm) diparse terpisah menjadi `sumber/hasyiyah.json` (dibuka dengan `python3 ambil.py --hs pN` atau dicari dengan `python3 cari.py hasyiyah "…"`).
- **Pembanding Matan (`sumber/openiti-matan.txt`)**: `0895AbuCabdAllahSanusi.MatnSanusiyya.JK001240-ara1` dari OpenITI (16 hlm, lengkap tanpa pemotongan).
- **Daftar beda Matan**: `sumber/banding-matan.txt` (60 baris perbedaan antara `(ص)` di Thahabi dan matan penuh OpenITI).

### Koreksi salah cetak & pelengkapan matan terpotong
Pada beberapa tempat di edisi digital Thahabi, lafaz `(ص)` disingkat/terpotong (mis. `p5`, `p10`, `p11`, `p25`, `p30`, `p39`, `p56`) atau terdapat salah ketik jelas (mis. `والممثلة` → `والمماثلة`, `وكدا` → `وكذا`, `يستجيل` → `يستحيل`, `وبوجب` → `ويوجب`).
1. Cek `sumber/banding-matan.txt` dan `python3 ambil.py --oi` sebelum menulis `mt`.
2. Catat koreksi di `sumber/koreksi/<agen>.json`:
   ```json
   [{"id": "p25", "bagian": "mt", "salah": "يستجيل عليه تعالى", "benar": "يستحيل عليه العجز عن ممكن ما", "alasan": "salah cetak 'yastajil' dan ekor matan terpotong dibanding OpenITI JK_001240"}]
   ```
3. Tulis `mt` / `sr` dengan teks yang sudah benar. `cek_mutu.py` memvalidasi terhadap teks setelah koreksi.

## 3. Struktur Kitab & Id

| Bab | Judul | Hlm | Pasal | Unit |
|---|---|---|---|---|
| 0 | Muqaddimah & Khutbah al-Kitab | 2–24 | — | `m1`–`m2` (2 unit) |
| 1 | Hamdalah & Pembagian Hukum | 25–50 | `p1`–`p2` | 3 unit |
| 2 | Sifat-Sifat Wajib bagi Allah | 51–119 | `p3`–`p19` | 19 unit |
| 3 | Sifat Mustahil & Ja'iz bagi Allah | 120–146 | `p20`–`p29` | 10 unit |
| 4 | Dalil-Dalil (Barahin) Ketuhanan | 147–172 | `p30`–`p38` | 9 unit |
| 5 | Kenabian & Dalil-Dalilnya | 173–189 | `p39`–`p42` | 6 unit |
| 6 | Kalimat Tauhid & Penutup | 190–238 | `p43`–`p56` | 27 unit |

Total: **6 Bab + Muqaddimah · 56 pasal · 76 unit bahasan · 1 berkas HTML (`dist/Ummul-Barahin.html`)**.

## 4. Format Berkas `syarah/NNN/<id>.json`

```json
{
  "id": "p10",
  "title": "Sifat Wahdaniyyah: Esa Dzat, Sifat, dan Perbuatan",
  "mt": [
    {"ar": "وَالْوَحْدَانِيَّةُ أَيْ لَا ثَانِيَ لَهُ فِي ذَاتِهِ وَلَا فِي صِفَاتِهِ وَلَا فِي أَفْعَالِهِ", "id": "Dan (wajib bagi Allah) Wahdaniyyah, yakni tiada yang kedua bagi-Nya pada Dzat-Nya, sifat-sifat-Nya, maupun perbuatan-perbuatan-Nya."}
  ],
  "sr": [
    {"ar": "يَعْنِى أَنَّ الْوَحْدَانِيَّةَ …", "id": "Maksudnya, bahwa sifat Wahdaniyyah …"}
  ],
  "ik": "<p>…</p>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr><tr><td><span class=\"lf\">…</span></td><td>…</td><td>…</td></tr></table>",
  "mfn": 4,
  "ex": "<h4>1. …</h4><p>…</p><div class=\"hujjah\"><p>…</p></div><figure class=\"dalil\"><p class=\"dq\" lang=\"ar\">…</p><figcaption>…</figcaption><cite>Hasyiyah ad-Dasuqi, hlm. 90</cite></figure>",
  "pp": "<div class=\"tbl pp\"><table><tr><th>Masalah</th><th>Pendapat lain</th><th>Ahlussunnah</th><th>Keterangan</th></tr><tr><td>…</td><td>…</td><td>…</td><td>…</td></tr></table></div>",
  "sb": "<div class=\"syubhat\"><div class=\"sy-q\"><span class=\"sy-tag\">Syubhat</span><p>…</p></div><div class=\"sy-a\"><span class=\"sy-tag\">Jawaban</span><p>…</p></div></div>",
  "kr": "<p>…</p>",
  "nt": "<section class=\"nb nb-k\"><h5>Kekeliruan yang sering terjadi</h5><div class=\"kr\"><div class=\"k-x\"><span class=\"tag\">Keliru</span><p>…</p></div><div class=\"k-b\"><span class=\"tag\">Yang benar</span><p>…</p></div></div></section>",
  "uj": "<div class=\"uji\"><details class=\"uji-q\"><summary>Pertanyaan 1…</summary><div class=\"uji-a\"><p>Jawaban &amp; alasan kalam…</p></div></details></div>"
}
```

### Aturan field:
- `mt` (wajib bila unit memiliki `mt` di `data.json`): potongan `{"ar","id"}` ≤ 75 kata Arab per potongan, harakat lengkap (rasio ≥ 0,58), terjemah ≥ 0,95× panjang Arab.
- `sr` (wajib untuk semua unit): potongan `{"ar","id"}` ≤ 75 kata Arab per potongan, harakat lengkap, terjemah ≥ 0,95× panjang Arab.
- `ik` (wajib di bagian pertama tiap pasal, bukan muqaddimah): **Inti Aqidah** ≥ 320 huruf (apa yang ditetapkan, dinafikan, dan posisinya dalam 50 *'aqa'id*).
- `mf` + `mfn` (wajib): tabel 3 kolom `Lafaz | Arti | Keterangan`, 3–16 baris sesuai panjang teks, fokus istilah kalam & mantiq.
- `ex` (wajib): `<h4>N. …</h4>` bernomor (min. 2–4), membedah definisi per *qaid*, alur dalil dalam `<div class="hujjah">`, kaitan antar-sifat, dan **mengintegrasikan intisari *Hasyiyah ad-Dasuqi*** disertai **kutipan Arab terverifikasi** dalam kotak `<figure class="dalil"><p class="dq" lang="ar">…</p><figcaption>…</figcaption><cite>Hasyiyah ad-Dasuqi, hlm. NN</cite></figure>` (min. 1 kutipan bila panjang hasyiyah unit ≥ 1.500 huruf; min. 2 bila ≥ 15.000 huruf). `cek_mutu.py` memverifikasi kutipan Arab cocok ≥ 90% dengan `sumber/hasyiyah.json` serta nomor halaman cocok (±1).
- `pp` (**Peta Pendapat & Aliran Kalam**): wajib (≥ 220 huruf) bila teks memuat tema khilaf/aliran kalam (Asy'ariyyah, Maturidiyyah, Mu'tazilah, Jabariyyah, Mujassimah, Falasifah/Thaba'i'iyyun, dll.); opsional di pasal non-khilaf. Wajib memakai `<div class="tbl pp"><table>…</table></div>` atau `.cards`.
- `sb` (**Syubhat & Jawabannya**, wajib non-muqaddimah): ≥ 280–1.100 huruf (proporsional), menyajikan 1–3 pasang `<div class="syubhat">` (`.sy-q` & `.sy-a`) — syubhat klasik (*in qila…*) maupun syubhat modern beserta jawaban Ahlussunnah berbasis dalil.
- `kr` (**Catatan Kritis & Takhrij**): wajib bila ada hadits (≥ 250 huruf, sebutkan derajatnya jujur); opsional untuk catatan nisbah ulama atau kaidah kehati-hatian *takfir*.
- `nt` & `uj`: wajib di bagian terakhir tiap pasal non-muqaddimah (`nt` memakai `.nb-k` + `.kr`; `uj` memakai `<div class="uji">` dengan ≥ 3 soal `<details class="uji-q"><summary>…</summary><div class="uji-a">…</div></details>`).
- Muqaddimah (`m1`, `m2`): wajib `title`, `sr`, `mf`, `ex` (`mt`, `ik`, `pp`, `sb`, `nt`, `uj` tidak wajib).

### `syarah/NNN/bab.json`
`bn`, `id`, `intro` (Bab 0 ≥ 350 huruf; Bab 1–6 ≥ 500 huruf), `ks` (`<ol class="ksl">` ≥ 350 huruf untuk Bab 1–6).

### `syarah/buku.json`
`pengantar` (≥ 900), `biografi` (≥ 1500: Imam as-Sanusi & Imam ad-Dasuqi), `metode` (≥ 1200: cara membaca Matan–Syarah + integrasi nukilan Hasyiyah ad-Dasuqi + sikap terhadap perbedaan kalam & hadits), `istilah` (≥ 1200: kamus istilah *hukum 'aqli, qidam, baqa', qiyam binafsih, wahdaniyyah, sifat nafsiyyah/salbiyyah/ma'ani/ma'nawiyyah, daur, tasalsul, kasb, 'aradh, jauhar*, dll. dalam `<dl class="ist">`), `peta` (≥ 400).

### `syarah/tokoh.json`
```json
"Imam as-Sanusi": {
  "ar": "أَبُو عَبْدِ اللَّهِ مُحَمَّدُ بْنُ يُوسُفَ السَّنُوسِيُّ",
  "w": "w. 895 H",
  "ket": "≥ 300 huruf biografi ringkas namun padat…",
  "kt": "≥ 35 huruf ciri khas atau karya utama…"
}
```

## 5. Gaya Bahasa & Ejaan
- Bahasa Indonesia baku, jernih, lugas, dan bernalar seperti guru pesantren mengajarkan ilmu tauhid dan mantiq — bukan gaya nasihat tasawuf dan bukan jargon akademis Barat.
- Hindari jargon akademis Barat (*epistemologis, ontologis, eksistensial, paradigma, hermeneutika*, dll.).
- Hindari kata internal (`unit`, `field`, `halaman ini`, `p10a`). Pakai "bahasan ini", "pasal kesepuluh", "bagian sebelumnya".
- Ejaan: **Al-Qur'an**, **taubat**, *radhiyallahu 'anhu*, *rahimahullah*, ﷺ.
- Ayat: `python3 cari.py ayat s:a` → `<span class="ay" data-r="s:a">﴿…﴾</span>` (≥ 5 kata dalam `<p class="ayb">…</p>`).

## 6. Alur Kerja Paralel
1. **Tahap 0**: `syarah/buku.json`, `syarah/000`–`006/bab.json`, dan tokoh utama (`syarah/tokoh.json`).
2. **Tahap 1**: `python3 ambil.py --bagi 1 N` (mis. `N = 6`–`10`) → fan-out sub-agen per paket. Tiap agen menulis unit + `tokoh-tambahan/<agen>.json` + `koreksi/<agen>.json` + `status/<agen>.json`, lalu `cek_mutu.py <id>` = 0.
3. **Tahap 2**: `python3 gabung.py` → `python3 cek_mutu.py --semua` = 0 → `python3 build.py` → `python3 audit.py 1` → audit isi & SVG (`cek_svg.py jilid-1 --foto`).
