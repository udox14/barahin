# Aturan Wajib Proyek Syarah *Ummul Barahin* (`udox14/barahin`)

**Perintah singkat Udox:**
- sampel belum ada → jalankan `PROMPT-SAMPEL.md`, lalu berhenti untuk ditinjau.
- setelah sampel disetujui, "gas lanjut sampai kelar" → jalankan `PROMPT-PENUH.md` seluruhnya.
- jika sumber perlu diunduh ulang → `PROMPT-SUMBER.md`.

Wajib dibaca di awal sesi: `PANDUAN.md`, `PROGRES.md`, `SVG.md` (bila akan menggambar). Jangan membaca `data.json`, `sumber/hasyiyah.json`, `sumber/thahabi.txt`, atau `dist/*.html` utuh; pakai `ambil.py` dan `cari.py`.

## 1. Gerbang Mutu (mandiri)
- Setiap unit yang ditulis/diubah **wajib** `python3 cek_mutu.py <id>` → `TOTAL ISSUES: 0`, lalu `python3 cek_mutu.py pN` = 0 setelah semua bagian pasal selesai.
- Ambang (`AMBANG` di `cek_mutu.py`), `SVG.md`, `contoh-svg/`, `data.json`, `jilid.json` hanya diubah atas izin Udox.

## 2. Matan, Syarah, dan Hasyiyah
- **Matan (`mt`) dan Syarah (`sr`) wajib ditampilkan lengkap dan terpisah**:
  - `mt` = potongan `{"ar","id"}` selang-seling (Matan dulu, bila unit memiliki `mt` di `data.json`).
  - `sr` = potongan `{"ar","id"}` selang-seling (Syarah Imam as-Sanusi lengkap).
  - Gabungan `ar` tanpa harakat = teks sumber `data.json` persis setelah koreksi di `sumber/koreksi/<agen>.json`. Harakat **lengkap**.
- **Pelengkap Hasyiyah ad-Dasuqi (`hs`)**: intisari/catatan pilihan dari `python3 ambil.py --hs <id>` — bukan menyalin mentah seluruh hasyiyah. Berisi ta'rif penting, jawaban atas *in qila… ujiba…*, atau catatan halus yang memperjelas matan/syarah.
- **Salah cetak & matan terpotong di Thahabi**: cek `sumber/banding-matan.txt` dan `python3 ambil.py --oi`. Perbaikan yang jelas ditulis di `sumber/koreksi/<agen>.json` (`id`, `bagian`: `"mt"`/`"sr"`, `salah`, `benar`, `alasan`). Jangan mengubah `data.json` dengan tangan.

## 3. Isi
- Satu pasal dikerjakan utuh oleh satu agen. `ik` hanya di bagian pertama; `nt` & `mh` wajib di bagian terakhir.
- Hadits yang dikutip dalam matan/syarah → `kr` jujur tentang derajatnya. **Dilarang mengarang** kutipan Arab, nama kitab, nomor hadits, atau halaman.
- Perbedaan pendapat ilmu kalam (Asy'ariyyah, Maturidiyyah, Mu'tazilah, *af'al al-'ibad*, *kalam nafsi*, *kasb*, *hukm 'adi*) dijelaskan secara adil, lurus, dan santun sesuai manhaj Ahlussunnah wal Jama'ah.
- Bahasa Indonesia hangat & baku; tanpa jargon akademis Barat; tanpa kata internal (`unit`, `p12a`, `halaman ini`); **Al-Qur'an**, **taubat**.

## 4. Kerja Paralel
- Agen hanya menyentuh berkas unit paketnya + `syarah/tokoh-tambahan/<agen>.json` + `sumber/koreksi/<agen>.json` + `status/<agen>.json`.
- Tokoh: `<b class="tkh" data-t="Kunci">` pada penyebutan pertama per bahasan; entri lengkap (`ar`, `w`, `ket` ≥ 300, `kt` ≥ 35). **Jangan** menjalankan `gabung.py` saat kerja paralel.
- Dilarang: menunggu agen lain, mengedit `PROGRES.md` bersamaan (orkestrator saja), uji render SVG saat menulis (itu tugas audit akhir).

## 5. SVG
- Opsional, maks. 1 per pasal, salin kerangka `contoh-svg/`, cek statis lewat `cek_mutu.py`.

## 6. Larangan Keras
`<a href="#…">`, mengubah `data.json` dengan tangan, meringkas/mengurangi matan atau syarah, menyalin mentah seluruh Hasyiyah ke `hs`, mengarang rujukan hadits/kitab, menurunkan ambang demi lolos pemeriksaan.
