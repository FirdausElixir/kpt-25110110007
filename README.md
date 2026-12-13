# kpt-25110110007

# Proyek PTS & PAS - Komputasi Paralel dan Terdistribusi

# 1. Identitas
* Nama: Muhammad Firdaus.
* NIM: 25110110007
* Kelas: Hybrid Class Sore & Sabtu.

# 2. Kasus
* Nomor: 1
* Judul: Hitung telur di rak penetasan
* Data: N gambar grayscale 512 x 512, gambar ke-i dari rng(i), SEED = NIM; latar 70..90 per piksel, 20..60 telur berupa lingkaran tidak saling tumpang (jari-jari 10..24, tepi 2 piksel bernilai 200..240, isi 150..   180), lalu derau -10..10 per piksel, dipotong ke 0..255.

# 3. Cara Menjalankan
* Generate data kecil (tes): `python data/gen_data.py --n 5 --seed <NIM> --out data_test`
* Generate data skala PTS: `python data/gen_data.py --n <N> --seed <NIM> --out data`
* Serial: `python src/serial.py --data data`
* Paralel: `python src/paralel.py --data data --worker <p>`
* Unit test: `python -m unittest discover tests -v`

# 4. Ringkasan Hasil

**Dataset & pengukuran:** 10 gambar grayscale `512 x 512` (`--seed 25110110007`, total 430 telur asli), diukur menggunakan `ukur/ukur_skala.py` (`--repeats 3`, nilai `cek` konsisten `30857` di semua baris).
**Waktu eksekusi (rata-rata 3 ulangan):**
  - `serial`: ~58.02 detik (`59.1402s`, `56.5047s`, `58.4077s`)
  - `worker = 1`: ~57.87 detik (`58.3394s`, `56.6729s`, `58.5914s`)
  - `worker = 2`: ~70.29 detik (`72.5348s`, `68.2883s`, `70.0625s`)
  - `worker = 4`: ~48.19 detik (`49.1175s`, `47.3331s`, `48.1306s`)
  - `worker = 8`: ~57.31 detik rata-rata (`34.3819s`, `32.9689s`, dan `104.5874s` pada ulangan ke-3)
- **Kesimpulan:** Konfigurasi `worker = 4` konsisten mempercepat proses dibanding `serial` (~1.20x rata-rata), `worker = 2` lebih lambat karena *overhead* paralelisasi, dan `worker = 8` mencatat waktu tercepat pada dua ulangan awal (~33–34s) sebelum melonjak pada ulangan ke-3.

# 5. Pernyataan AI
# J01
* **Tanggal:** 12 Desember 2026
* **Tujuan:** Menyiapkan fondasi repositori kpt-25110110007, melengkapi README.md dan .gitignore, serta menyusun draf awal kode Kasus 1 (hitung telur di rak penetasan).
* **Prompt:** "Buatkan kerangka awal proyek Kasus 1 (hitung telur di rak penetasan) dengan seed berbasis NIM, pemisahan logika serial dan paralel, skrip ukur skala, serta unit test awal sesuai struktur folder repositori."
* **Ringkasan jawaban Al:** Memberikan draf awal README.md, .gitignore, JURNAL-AI.md, data/gen_data.py, src/serial.py, src/paralel.py, ukur/ukur_skala.py, dan tests/test_benar.py.
* **Dipakai/ditolak:** Dipakai sebagai draf awal di README.md, .gitignore, data/gen_data.py, src/serial.py, src/paralel.py, ukur/ukur_skala.py, dan tests/test_benar.py (lengkapi hash commit setelah di-commit).
* **Bukti:** Diuji dengan `python -m unittest discover tests -v > hasil/test_benar.txt 2>&1` dan hasilnya dicatat di `hasil/test_benar.txt`.
* **Yang dipelajari:** Pembangkitan data deterministik per gambar dengan seed NIM, deteksi lingkaran berbasis Hough buatan sendiri, paralelisasi proses per gambar, dan format pencatatan jurnal.

# J02

- **Tanggal:** 13 Desember 2026
- **Tujuan:** Membangkitkan dataset skala PTS (`N = 10`), menjalankan `ukur/ukur_skala.py` hingga menghasilkan `hasil/ukur_skala.csv`, dan mengisi bagian `4. Ringkasan Hasil` pada `README.md`.
- **Prompt / Aktivitas:** Menjalankan `py data/gen_data.py --n 10 --seed 25110110007 --out data`, menjalankan `py ukur/ukur_skala.py`, memeriksa output `hasil/ukur_skala.csv`, dan menyusun ringkasan performa untuk `README.md`.
- **Dipakai/ditolak:** Memakai argumen `--n 10` (bukan `-n 10`) pada `gen_data.py` dari direktori root repositori, lalu memakai ringkasan metrik `hasil/ukur_skala.csv` (`N = 10`, `--repeats 3`, `cek = 30857`) untuk `README.md`.
- **Bukti:** Output terminal `Selesai membuat 10 gambar di 'data' (total telur asli: 430)`, `CSV tersimpan di hasil/ukur_skala.csv`, serta pembaruan bagian `4. Ringkasan Hasil` di `README.md`.
- **Yang dipelajari:** Dampak *overhead* paralelisasi antar jumlah *worker* (`serial`, `1`, `2`, `4`, `8`), konsistensi nilai `cek`, dan pentingnya menjalankan perintah dari direktori root proyek.
