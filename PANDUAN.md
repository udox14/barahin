# PANDUAN Syarah *Ummul Barahin*

> **Status: DRAF v0.1 (2026-12-25)** — menunggu sampel kalibrasi disetujui Udox sebelum dikunci menjadi v1.0. Diadaptasi dari pola kerja `udox14/mughtarrin`.

## 1. Tujuan & Watak Kitab

Buku digital *Ummul Barahin* (*al-'Aqidah as-Sanusiyyah ash-Shughra*) dan *Syarah*-nya karya al-Imam Abu 'Abdillah Muhammad bin Yusuf as-Sanusi al-Hasani (w. 895 H) untuk pembaca web Maktabah (Kitabuna), dengan susunan:
1. **Matan *Ummul Barahin* (`mt`) & Terjemah** — tampil lengkap, dipotong per batas makna dan dipasangkan selang-seling Arab–Indonesia.
2. **Syarah Imam as-Sanusi (`sr`) & Terjemah** — tampil lengkap tepat di bawah matan, dipotong per batas makna dan dipasangkan selang-seling Arab–Indonesia.
3. **Pelengkap Hasyiyah ad-Dasuqi (`hs`)** — **bukan** teks penuh hasyiyah, melainkan intisari/catatan pilihan dari *Hasyiyah* Syaikh Muhammad bin Ahmad bin 'Arafah ad-Dasuqi (w. 1230 H) yang memperjelas definisi, syarat, atau sanggahan-jawaban (*in qila… ujiba…*) pada pasal tersebut.
4. **Perangkat belajar lengkap**: Inti Pasal (`ik`), Kosakata & Istilah (`mf`), Penjelasan (`ex`), Cermin Zaman (`cz`), Pegangan Iman & Penerapan (`am`), Catatan Kritis (`kr`), Miskonsepsi (`nt`), dan Muhasabah Iman (`mh`).

Watak kitab: **kitab dasar aqidah Ahlussunnah wal Jama'ah (Asy'ariyyah)** yang merangkai hukum akal (*wajib, mustahil, ja'iz*), dua puluh sifat Allah beserta dalil aqli & naqlinya, sifat para Rasul beserta dalilnya, dan penyimpulan seluruh aqidah ke dalam dua kalimat syahadat.

## 2. Sumber Teks

- **Utama (`data.json` & `sumber/hasyiyah.json`)**: edisi digital *Hasyiyah ad-Dasuqi 'ala Ummil Barahin* (Mathba'ah 'Isa al-Babi al-Halabi, 238 hlm., `thahabi.org/book/25846`), diunduh dengan `sumber/ambil_thahabi.py` → `sumber/thahabi.txt` (arsip mentah: `sumber/thahabi-raw.zip`).
  - Bagian atas (`Matan + Syarah Imam as-Sanusi`, ±26.508 kata) diparse menjadi `data.json`.
  - Bagian bawah (`Hasyiyah ad-Dasuqi`, ±142.300 kata, 237 hlm) diparse terpisah menjadi `sumber/hasyiyah.json` (dibuka dengan `python3 ambil.py --hs pN` atau dicari dengan `python3 cari.py hasyiyah "…"`).
- **Pembanding Matan (`sumber/openiti-matan.txt`)**: `0895AbuCabdAllahSanusi.MatnSanusiyya.JK001240-ara1` dari OpenITI (16 hlm, lengkap tanpa pemotongan).
- **Daftar beda Matan**: `sumber/banding-matan.txt` (60 baris perbedaan antara `(ص)` di Thahabi dan matan penuh OpenITI).

### Koreksi salah cetak & pelengkapan matan terpotong
Pada beberapa tempat di edisi digital Thahabi, lafaz `(ص)` disingkat/terpotong (mis. `p5`, `p11`, `p25`, `p30`, `p39`, `p56`) atau terdapat salah ketik jelas (mis. `والممثلة` → `والمماثلة`, `وكدا` → `وكذا`, `يستجيل` → `يستحيل`, `وبوجب` → `ويوجب`).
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
  "title": "Sifat Wahdaniyyah: Esa Zat, Sifat, dan Perbuatan",
  "mt": [
    {"ar": "وَالْوَحْدَانِيَّةُ أَيْ لَا ثَانِيَ لَهُ فِي ذَاتِهِ وَلَا فِي صِفَاتِهِ وَلَا فِي أَفْعَالِهِ.", "id": "Dan (wajib bagi Allah) Wahdaniyyah, yakni tiada yang kedua bagi-Nya pada zat-Nya, sifat-sifat-Nya, maupun perbuatan-perbuatan-Nya."}
  ],
  "sr": [
    {"ar": "يَعْنِي أَنَّ الْوَحْدَانِيَّةَ …", "id": "Maksudnya, bahwa sifat Wahdaniyyah …"}
  ],
  "ik": "<p>…</p>",
  "mf": "<table><tr><th>Lafaz</th><th>Arti</th><th>Keterangan</th></tr><tr><td><span class=\"lf\">…</span></td><td>…</td><td>…</td></tr></table>",
  "mfn": 4,
  "ex": "<h4>1. …</h4><p>…</p><h4>2. …</h4><p>…</p>",
  "hs": "<p>Dalam <em>Hasyiyah</em>-nya, <b class=\"tkh\" data-t=\"Ad-Dasuqi\">Imam ad-Dasuqi</b> menambahkan rincian …</p>",
  "cz": "<p>…</p>",
  "am": "<ol class=\"langkah\"><li><b>…</b>…</li></ol>",
  "kr": "<p>…</p>",
  "nt": "<section class=\"nb nb-k\"><h5>Kekeliruan yang sering terjadi</h5><div class=\"kr\"><div class=\"k-x\"><span class=\"tag\">Keliru</span><p>…</p></div><div class=\"k-b\"><span class=\"tag\">Yang benar</span><p>…</p></div></div></section>",
  "mh": "<ul class=\"mhs\"><li>…</li><li>…</li><li>…</li></ul>"
}
```

### Aturan field:
- `mt` (wajib bila unit memiliki `mt` di `data.json`): potongan `{"ar","id"}` ≤ 75 kata Arab per potongan, harakat lengkap (rasio ≥ 0,58), terjemah ≥ 0,95× panjang Arab.
- `sr` (wajib untuk semua unit): potongan `{"ar","id"}` ≤ 75 kata Arab per potongan, harakat lengkap, terjemah ≥ 0,95× panjang Arab.
- `ik` (wajib di bagian pertama tiap pasal, bukan muqaddimah): ≥ 320 huruf.
- `mf` + `mfn` (wajib): tabel 3 kolom `Lafaz | Arti | Keterangan`, 3–16 baris sesuai panjang teks.
- `ex` (wajib): `<h4>N. …</h4>` bernomor (min. 2–4), menjelaskan makna global, struktur dalil, dan kaitan antar-sifat.
- `hs` (wajib untuk bukan muqaddimah): ≥ 250 huruf, **intisari pilihan dari *Hasyiyah ad-Dasuqi*** pada halaman pasal tersebut (`python3 ambil.py --hs <id>`). Boleh mengutip istilah/ungkapan kunci Arab pendek dalam `<span class="ai" lang="ar">…</span>`.
- `cz` (wajib bukan muqaddimah): ≥ 280 huruf, contoh nyata di kehidupan modern (sains, keraguan iman, media sosial, pesantren/kampus).
- `am` (wajib bukan muqaddimah): ≥ 260 huruf, memuat `<ol class="langkah">`, `.kasus`, atau `.cards`.
- `kr`: wajib bila ada hadits (sebutkan derajatnya jujur) atau isu kalam penting (*af'al al-'ibad*, *kalam nafsi*, Mu'tazilah, dll.).
- `nt` & `mh`: wajib di bagian terakhir tiap pasal (`mh` ≥ 3 butir orang pertama).
- Muqaddimah (`m1`, `m2`): wajib `title`, `sr`, `mf`, `ex` (`mt`, `ik`, `hs`, `cz`, `am`, `nt`, `mh` tidak wajib).

### `syarah/NNN/bab.json`
`bn`, `id`, `intro` (Bab 0 ≥ 350 huruf; Bab 1–6 ≥ 500 huruf), `ks` (`<ol class="ksl">` ≥ 350 huruf untuk Bab 1–6).

### `syarah/buku.json`
`pengantar` (≥ 900), `biografi` (≥ 1500: Imam as-Sanusi & Imam ad-Dasuqi), `metode` (≥ 1200: cara membaca Matan–Syarah–Hasyiyah + sikap terhadap perbedaan kalam & hadits), `istilah` (≥ 1200: kamus istilah *hukum 'aqli, qidam, baqa', qiyam binafsih, wahdaniyyah, sifat nafsiyyah/salbiyyah/ma'ani/ma'nawiyyah, daur, tasalsul, kasb, 'aradh, jauhar*, dll. dalam `<dl class="ist">`), `peta` (≥ 400).

### `syarah/tokoh.json`
```json
"Imam as-Sanusi": {
  "ar": "أَبُو عَبْدِ اللهِ مُحَمَّدُ بْنُ يُوسُفَ السَّنُوسِيُّ",
  "w": "w. 895 H",
  "ket": "≥ 300 huruf biografi ringkas namun padat…",
  "kt": "≥ 35 huruf ciri khas atau karya utama…"
}
```

## 5. Gaya Bahasa & Ejaan
- Bahasa Indonesia baku, jernih, hangat seperti guru pesantren menjelaskan ilmu tauhid.
- Hindari jargon akademis Barat (*epistemologis, ontologis, eksistensial, paradigma, hermeneutika*, dll.).
- Hindari kata internal (`unit`, `field`, `halaman ini`, `p10a`). Pakai "bahasan ini", "pasal ke-10", "bagian sebelumnya".
- Ejaan: **Al-Qur'an**, **taubat**, *radhiyallahu 'anhu*, *rahimahullah*, ﷺ.
- Ayat: `python3 cari.py ayat s:a` → `<span class="ay" data-r="s:a">﴿…﴾</span>` (≥ 5 kata dalam `<p class="ayb">…</p>`).

## 6. Alur Kerja Paralel
1. **Tahap 0**: `syarah/buku.json`, `syarah/000`–`006/bab.json`, dan tokoh utama (`syarah/tokoh.json`).
2. **Tahap 1**: `python3 ambil.py --bagi 1 N` (mis. `N = 6`–`10`) → fan-out sub-agen per paket. Tiap agen menulis unit + `tokoh-tambahan/<agen>.json` + `koreksi/<agen>.json` + `status/<agen>.json`, lalu `cek_mutu.py <id>` = 0.
3. **Tahap 2**: `python3 gabung.py` → `python3 cek_mutu.py --semua` = 0 → `python3 build.py` → `python3 audit.py 1` → audit isi & SVG (`cek_svg.py jilid-1 --foto`).
