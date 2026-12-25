Kerjakan **sampel kalibrasi** Syarah *Ummul Barahin* di repo `udox14/barahin` (branch `main`). Sampel ini menjadi **acuan emas** seluruh kitab.

1. Baca `AGENTS.md`, `PANDUAN.md`, `PROGRES.md`, `SVG.md`, dan `sumber/banding-matan.txt`.
2. Bahan bersama versi sampel:
   - `syarah/buku.json` → `python3 cek_mutu.py buku` = 0
   - `syarah/001/bab.json` dan `syarah/002/bab.json` → `python3 cek_mutu.py bab N` = 0
   - `syarah/tokoh.json`: entri lengkap untuk tokoh di pasal sampel (Imam as-Sanusi, Imam ad-Dasuqi, Imam al-Asy'ari, dll.) → `python3 cek_mutu.py tokoh` = 0
3. **Pasal sampel** (rekomendasi):
   - **`p2`** (*Hukum 'Aqli & pembagian hukum* — `p2a` dan `p2b`), karena memuat **Matan + Syarah panjang** yang dipecah 2 bagian dan **Hasyiyah ad-Dasuqi** yang sangat kaya definisi & sanggahan.
   - **`p10`** (*Sifat Wahdaniyyah*), pendek namun padat (pembahasan *kamm muttashil/munfashil* di Hasyiyah).
   - Cek Hasyiyah tiap pasal dengan `python3 ambil.py --hs p2` / `python3 ambil.py --hs p10`, lalu integrasikan ke dalam `ex` beserta kotak kutipan terverifikasi `<figure class="dalil">`.
   - Wajib: `python3 cek_mutu.py <id>` = 0 untuk setiap unit, dan `python3 cek_mutu.py p2` / `p10` = 0.
4. `python3 build.py` → buka `dist/Ummul-Barahin.html`, periksa pengantar, Bab 1–2, `p2a`, `p2b`, `p10` pada mode terang & gelap serta layar HP. Pastikan Matan & Terjemah selang-seling tampil di atas, Syarah & Terjemah selang-seling di bawahnya, nukilan Hasyiyah ad-Dasuqi (`figure.dalil`) menyatu rapi di Penjelasan, serta Peta Aliran, Syubhat & Jawabannya, dan Uji Paham Aqidah tampil bersih.
5. Perbarui `PROGRES.md` (posisi: **sampel siap ditinjau Udox**), commit & push. Jangan mengunci `PANDUAN.md` sebelum disetujui Udox.
