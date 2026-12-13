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
* Akan diisi setelah pengukuran skala PTS dan uji beban PAS selesai.

# 5. Pernyataan AI
# J01
* **Tanggal:** 12 Desember 2026
* **Tujuan:** Menyiapkan fondasi repositori kpt-25110110007, melengkapi README.md dan .gitignore, serta menyusun draf awal kode Kasus 1 (hitung telur di rak penetasan).
* **Prompt:** "Buatkan kerangka awal proyek Kasus 1 (hitung telur di rak penetasan) dengan seed berbasis NIM, pemisahan logika serial dan paralel, skrip ukur skala, serta unit test awal sesuai struktur folder repositori."
* **Ringkasan jawaban Al:** Memberikan draf awal README.md, .gitignore, JURNAL-AI.md, data/gen_data.py, src/serial.py, src/paralel.py, ukur/ukur_skala.py, dan tests/test_benar.py.
* **Dipakai/ditolak:** Dipakai sebagai draf awal di README.md, .gitignore, data/gen_data.py, src/serial.py, src/paralel.py, ukur/ukur_skala.py, dan tests/test_benar.py (lengkapi hash commit setelah di-commit).
* **Bukti:** Diuji dengan `python -m unittest discover tests -v > hasil/test_benar.txt 2>&1` dan hasilnya dicatat di `hasil/test_benar.txt`.
* **Yang dipelajari:** Pembangkitan data deterministik per gambar dengan seed NIM, deteksi lingkaran berbasis Hough buatan sendiri, paralelisasi proses per gambar, dan format pencatatan jurnal.
