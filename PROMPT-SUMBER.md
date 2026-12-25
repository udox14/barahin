Unduh ulang dan ekstrak teks sumber *Ummul Barahin* bila berkas di `sumber/` belum ada atau perlu diperbarui.

1. Sumber utama: *Hasyiyah ad-Dasuqi 'ala Ummil Barahin* (Mathba'ah 'Isa al-Babi al-Halabi, 238 hlm., `thahabi.org/book/25846`):
   ```bash
   python3 sumber/ambil_thahabi.py
   ```
   Hasil: `sumber/thahabi.txt`, `sumber/thahabi-toc.json`, `sumber/thahabi-laporan.txt`, `sumber/thahabi-raw.zip`.
2. Sumber pembanding Matan (OpenITI):
   ```bash
   gh api "repos/OpenITI/0900AH/contents/data/0895AbuCabdAllahSanusi/0895AbuCabdAllahSanusi.MatnSanusiyya/0895AbuCabdAllahSanusi.MatnSanusiyya.JK001240-ara1" --jq .content | base64 -d > sumber/openiti-matan.txt
   ```
3. Parse ulang menjadi `data.json` dan `sumber/hasyiyah.json`:
   ```bash
   python3 sumber/parse.py
   ```
4. Periksa `sumber/laporan-parse.txt` (harus **56 pasal**, **6 bab + Muqaddimah**, dan 237 hlm Hasyiyah) serta jalankan `python3 ambil.py --daftar`.
