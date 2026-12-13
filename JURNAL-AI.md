# J01
* **Tanggal:** 12 Desember 2026
* **Tujuan:** Menyiapkan fondasi repositori kpt-25110110007, melengkapi README.md dan .gitignore, serta menyusun draf awal kode Kasus 1 (hitung telur di rak penetasan).
* **Prompt:** "Buatkan kerangka awal proyek Kasus 1 (hitung telur di rak penetasan) dengan seed berbasis NIM, pemisahan logika serial dan paralel, skrip ukur skala, serta unit test awal sesuai struktur folder repositori."
* **Ringkasan jawaban Al:** Memberikan draf awal README.md, .gitignore, JURNAL-AI.md, data/gen_data.py, src/serial.py, src/paralel.py, ukur/ukur_skala.py, dan tests/test_benar.py.
* **Dipakai/ditolak:** Dipakai sebagai draf awal di README.md, .gitignore, data/gen_data.py, src/serial.py, src/paralel.py, ukur/ukur_skala.py, dan tests/test_benar.py (lengkapi hash commit setelah di-commit).
* **Bukti:** Diuji dengan `python -m unittest discover tests -v > hasil/test_benar.txt 2>&1` dan hasilnya dicatat di `hasil/test_benar.txt`.
* **Yang dipelajari:** Pembangkitan data deterministik per gambar dengan seed NIM, deteksi lingkaran berbasis Hough buatan sendiri, paralelisasi proses per gambar, dan format pencatatan jurnal.
*
