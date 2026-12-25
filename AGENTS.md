# Aturan Wajib Proyek Syarah *Ummul Barahin* (`udox14/barahin`)

**Perintah singkat Udox:**
- sampel belum ada → jalankan `PROMPT-SAMPEL.md`, lalu berhenti untuk ditinjau.
- setelah sampel disetujui, "gas lanjut sampai kelar" → jalankan `PROMPT-PENUH.md` seluruhnya.
- jika sumber perlu diunduh ulang → `PROMPT-SUMBER.md`.

Wajib dibaca di awal sesi: `PANDUAN.md`, `PROGRES.md`, `SVG.md` (bila akan menggambar). Jangan membaca `data.json`, `sumber/hasyiyah.json`, `sumber/thahabi.txt`, atau `dist/*.html` utuh; pakai `ambil.py` dan `cari.py`.

## 1. Gerbang Mutu (mandiri)
- Setiap unit yang ditulis/diubah **wajib** `python3 cek_mutu.py <id>` → `TOTAL ISSUES: 0`, lalu `python3 cek_mutu.py pN` = 0 setelah semua bagian pasal selesai.
- Ambang (`AMBANG` di `cek_mutu.py`), `SVG.md`, `contoh-svg/`, `data.json`, `jilid.json` hanya diubah atas izin Udox.

## 2. Matan, Syarah, dan *Hasyiyah ad-Dasuqi*
- **Matan (`mt`) dan Syarah (`sr`) wajib ditampilkan lengkap dan terpisah**:
  - `mt` = potongan `{"ar","id"}` selang-seling (Matan dulu, bila unit memiliki `mt` di `data.json`).
  - `sr` = potongan `{"ar","id"}` selang-seling (Syarah Imam as-Sanusi lengkap).
  - Gabungan `ar` tanpa harakat = teks sumber `data.json` persis setelah koreksi di `sumber/koreksi/<agen>.json`. Harakat **lengkap**.
- ***Hasyiyah ad-Dasuqi* menyatu di dalam Penjelasan (`ex`)** (pola *Ithaf* pada seri *Ihya'*): bukan bagian terpisah dan bukan salinan mentah seluruh hasyiyah, melainkan dipadukan alami ke dalam `ex` dengan **kotak kutipan Arab terverifikasi** `<figure class="dalil"><p class="dq" lang="ar">…</p><figcaption>…</figcaption><cite>Hasyiyah ad-Dasuqi, hlm. NN</cite></figure>` yang dicocokkan langsung dengan `sumber/hasyiyah.json` oleh `cek_mutu.py`.
- **Salah cetak & matan terpotong di Thahabi**: cek `sumber/banding-matan.txt` dan `python3 ambil.py --oi`. Perbaikan yang jelas ditulis di `sumber/koreksi/<agen>.json` (`id`, `bagian`: `"mt"`/`"sr"`, `salah`, `benar`, `alasan`). Jangan mengubah `data.json` dengan tangan.

## 3. Isi (Khas Ilmu Tauhid & Kalam)
- Satu pasal dikerjakan utuh oleh satu agen. `ik` (Inti Aqidah) hanya di bagian pertama; `nt` (Miskonsepsi) & `uj` (Uji Paham Aqidah) wajib di bagian terakhir.
- Pendekatan lugas dan bernalar khas **Ilmu Kalam & Mantiq**: bedah definisi per *qaid*, alur dalil dalam `<div class="hujjah">`, Peta Pendapat & Aliran (`pp`), serta Syubhat & Jawabannya (`sb`) — bukan gaya nasihat tasawuf.
- Hadits yang dikutip dalam matan/syarah → `kr` jujur tentang derajatnya. **Dilarang mengarang** kutipan Arab (termasuk nukilan Hasyiyah), nama kitab, nomor hadits, atau nomor halaman.
- Perbedaan pendapat ilmu kalam (Asy'ariyyah, Maturidiyyah, Mu'tazilah, Jabariyyah, Mujassimah, Falasifah, *af'al al-'ibad*, *kalam nafsi*, *kasb*, *hukm 'adi*) dijelaskan secara adil, lurus, dan santun sesuai manhaj Ahlussunnah wal Jama'ah.
- Bahasa Indonesia jernih & baku; tanpa jargon akademis Barat; tanpa kata internal (`unit`, `p12a`, `halaman ini`); **Al-Qur'an**, **taubat**.

## 4. Kerja Paralel
- Agen hanya menyentuh berkas unit paketnya + `syarah/tokoh-tambahan/<agen>.json` + `sumber/koreksi/<agen>.json` + `status/<agen>.json`.
- Tokoh: `<b class="tkh" data-t="Kunci">` pada penyebutan pertama per bahasan; entri lengkap (`ar`, `w`, `ket` ≥ 300, `kt` ≥ 35). **Jangan** menjalankan `gabung.py` saat kerja paralel.
- Dilarang: menunggu agen lain, mengedit `PROGRES.md` bersamaan (orkestrator saja), uji render SVG saat menulis (itu tugas audit akhir).

## 5. SVG
- Opsional, maks. 1 per pasal, salin kerangka `contoh-svg/`, cek statis lewat `cek_mutu.py`.

## 6. Larangan Keras
`<a href="#…">`, mengubah `data.json` dengan tangan, meringkas/mengurangi matan atau syarah, mengarang kutipan Arab/nomor halaman Hasyiyah atau rujukan hadits/kitab, menurunkan ambang demi lolos pemeriksaan.
