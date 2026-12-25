# Pedoman SVG Syarah *Ummul Barahin* (versi ringan)

> SVG di proyek ini **opsional** dan dibuat **sekali jalan** bersama tulisan bahasan. Tidak ada uji render oleh agen penulis, tidak ada putaran perbaikan per gambar. Uji render (`cek_svg.py`) dan perbaikan dilakukan **sekali di audit akhir jilid**.

## 1. Kapan menggambar

Gambar hanya bila lolos **uji 3 kalimat**: pembaca menangkap struktur pembagian kalam, alur dalil (*burhan*), atau peta sifat lebih cepat dari gambar daripada dari tiga kalimat prosa yang baik. Sebagian besar pasal cukup prosa dan kotak `.hujjah`. **Kuota: maksimal 1 SVG per pasal** (semua bagiannya dihitung bersama). Sasaran kasar: hanya ±20–30% pasal yang bergambar.

Layak digambar (maknanya berbentuk klasifikasi, struktur dalil, cakupan *ta'alluq*, atau perbandingan aliran):
- **pembagian hukum akal / sifat wajib–mustahil** (3 × 2 hukum 'aqli, 4 kelompok 20 sifat) → `matriks` / `pohon`
- **lapisan keesaan atau cakupan *ta'alluq* sifat** (5 penafian *Wahdaniyyah*, jangkauan *'Ilm / Qudrah / Sam'–Bashar*) → `radial` (contoh 04)
- **perbandingan dua kutub atau aliran kalam** (Ahlussunnah vs Mu'tazilah / Jabariyyah / Thaba'i'iyyun) → `cermin` (contoh 07) / `timbangan` (contoh 02)
- **alur *burhan* reduksi ke mustahil** (andaikan baru → butuh pencipta → *daur*/*tasalsul* → mustahil) → `alur` / `sungai` (contoh 03)
- **tingkatan hukum atau derajat dalil** → `spektrum` (contoh 05) / `tangga` (contoh 01)
- **irisan konsep** (kaitan *syahadatain* dengan 50 *'aqa'id*) → `venn` (contoh 06)

Tidak layak: daftar poin dimasukkan kotak, satu kutipan tunggal, uraian pendek yang sudah terang lewat prosa atau tabel.

## 2. Cara cepat: salin kerangka, jangan desain dari nol

1. Pilih contoh di `contoh-svg/` yang bentuknya paling cocok.
2. **Salin SVG-nya, ganti teks dan jumlah butirnya**, sesuaikan koordinat seperlunya. Jangan ubah sistem warna dan ukurannya.
3. Ganti awalan `id` di `<defs>` menjadi id unit (mis. `p10-g`).
4. Jalankan `python3 cek_mutu.py <id>` (pemeriksaan statis: kelas warna, viewBox, kepadatan). Selesai — lanjut kerja.

Hitung lebar teks sebelum menaruh label: `sv-s` ≈ 6,3 px/huruf, `sv-t` ≈ 7,8 px/huruf, `sv-h` ≈ 9 px/huruf. Maks. ±34 huruf per baris, maks. 3 baris per label, maks. 34 elemen teks per gambar. Jarak teks dari garis/tepi bentuk ≥ 8 px.

## 3. Warna (hanya kelas `sv-*`; tanpa `#hex`, tanpa `fill="…"` warna, tanpa `style=`)

| Makna dalam Ilmu Kalam | Kelas |
|---|---|
| **Zamrud/Aksen (acc)**: sifat wajib, posisi Ahlussunnah, kesimpulan *burhan*, titik fokus | `sv-acc`, `sv-acc-2`, `sv-acc-f`, `sv-ln-acc`, `sv-acc-t` |
| **Emas (gold)**: sifat ja'iz, ranah syariat/wahyu, kaidah pembeda | `sv-gold`, `sv-gold-2`, `sv-gold-f`, `sv-ln-gold`, `sv-gold-t` |
| **Ungu (q)**: catatan *nazhari*/mantiq, rincian *Hasyiyah*, perbandingan pendapat lain | `sv-q`, `sv-q-2`, `sv-q-f`, `sv-ln-q`, `sv-q-t` |
| **Merah (bad)**: sifat mustahil, kontradiksi (*daur*, *tasalsul*, *jam'u bainan-naqidhain*), penyimpangan aqidah — bukan hiasan | `sv-bad`, `sv-bad-2`, `sv-bad-f`, `sv-ln-bad`, `sv-bad-t` |
| Latar kanvas, netral | `sv-bg`, `sv-box`, `sv-ln`, `sv-arw` |
| Teks | `sv-h` judul 16 · `sv-t` label 14 · `sv-lb` 12,5 · `sv-s` keterangan 12 · `sv-n` KAPITAL 11 · `sv-big` 26 · `sv-ar` Arab 22 · `sv-on` teks di atas isi solid · `sv-mid`/`sv-end` perataan |
| Garis | `sv-tk` tebal, `sv-tp` tipis, `sv-dash`, `sv-dot`, `sv-rd`; transparansi `sv-o3`, `sv-o6`; gradasi `<stop class="sv-st-acc">` dst. |

Setiap gambar wajib memakai minimal satu warna kuat (`*-f`, `*-2`, `sv-ln-*`, atau gradasi). Satu titik fokus per gambar (paling besar/paling pekat).

## 4. Format wajib

```html
<figure class="viz"><p class="vt">Judul singkat gambar</p>
<svg viewBox="0 0 720 300" data-bentuk="radial" role="img" aria-label="Keterangan untuk pembaca layar">
  <defs>…id berawalan unik: p10-g…</defs>
  <rect x="0" y="0" width="720" height="300" rx="14" class="sv-bg"/>
  …
</svg><figcaption>Satu-dua kalimat (≥ 40 huruf) cara membaca gambar.</figcaption></figure>
```

`data-bentuk` dari katalog: `cermin`, `tangga`, `timbangan`, `sungai`, `radial`, `spektrum`, `venn`, `siklus`, `gunung`, `jembatan`, `perisai`, `piramida`, `timeline`, `pohon`, `peta`, `lingkaran`, `gelombang`, `simpul`, `kosmos`, `naskah`, `matriks`, `kartu`, `alur`.

## 5. Larangan

Flowchart kotak-panah sebagai pilihan bawaan (kotak ≥ 60% ditolak, kecuali `matriks`/`kartu`) · `font-size` < 11 · `<image>`/`<foreignObject>`/`<script>` · ﷺ di dalam SVG (tulis "Nabi") · penggambaran figuratif Dzat Allah, nabi, malaikat, atau jin · isi yang tidak ada dasarnya di matan, syarah, atau hasyiyah.
