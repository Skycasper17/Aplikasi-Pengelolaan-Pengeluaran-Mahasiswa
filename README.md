Aplikasi Pengelolaan Pengeluaran Mahasiswa

Deskripsi:

Aplikasi Pengelolaan Pengeluaran Mahasiswa merupakan aplikasi berbasis Command Line Interface (CLI) yang dibuat menggunakan Python. Aplikasi ini bertujuan membantu mahasiswa dalam mencatat, mengelola, mencari, dan melihat rekapitulasi pengeluaran sehari-hari.

Dengan aplikasi ini, mahasiswa dapat mengetahui jumlah pengeluaran serta mengelompokkan pengeluaran berdasarkan kategori.

====FITUR APLIKASI====

1. Melihat daftar pengeluaran.

2. Mencari pengeluaran berdasarkan nama.

3. Memfilter pengeluaran berdasarkan kategori.

4. Menghitung total seluruh pengeluaran.

5. Menambahkan data pengeluaran baru.

6. Menghapus data pengeluaran berdasarkan ID.

7. Melihat rekapitulasi pengeluaran per kategori.

8. Menyimpan dan membaca data menggunakan format CSV dan JSON.

====STRUKTUR DALAM FOLDER====

Aplikasi_Pengeluaran/
│
├── data/
│   ├── pengeluaran.csv
│   └── pengeluaran.json
│
├── pengeluaran/
│   ├── __init__.py
│   └── proses_data.py
│
├── main.py
└── README.md

Keterangan:

main.py: File utama untuk menjalankan aplikasi dan menampilkan menu.

pengeluaran/proses_data.py: Berisi fungsi untuk mengolah, mencari, menghitung, menambah, menghapus, serta membaca dan menyimpan data.

pengeluaran/__init__.py: Menandai folder pengeluaran sebagai package Python.

data/: Folder untuk menyimpan data pengeluaran dalam format CSV dan JSON.

README.md: File dokumentasi yang berisi informasi aplikasi dan petunjuk penggunaan.


=====PACKAGE DAN DEPENDENCY====

Aplikasi menggunakan package buatan sendiri dan modul bawaan Python (standard library).

pengeluaran: Package lokal yang berisi module pengolahan data.

csv: Digunakan untuk membaca dan menyimpan data pengeluaran dalam format CSV.

json: Digunakan untuk membaca dan menyimpan data pengeluaran dalam format JSON.

os: Digunakan untuk memeriksa keberadaan file dan mengelola folder penyimpanan data.

Aplikasi tidak memerlukan instalasi library eksternal.


====ALUR PROGRAM====

main.py berfungsi sebagai file utama yang menerima pilihan pengguna dan memanggil fungsi dari module pengeluaran.proses_data.

Module proses_data.py bertugas mengolah data serta menangani proses pembacaan dan penyimpanan data ke dalam folder data/.

Dengan pembagian tersebut, program menjadi lebih terstruktur dan setiap bagian memiliki tugas masing-masing.

====CARA MENGGUNAKAN PROGRAM====

## Cara Menjalankan dan Menggunakan Program ##

A. Persiapan

Sebelum menjalankan aplikasi, pastikan Python sudah terinstal pada komputer. Selanjutnya, buka folder proyek `Aplikasi_Pengeluaran` menggunakan Visual Studio Code.

 B. Menjalankan Program

1. Buka Visual Studio Code.
2. Pilih folder proyek `Aplikasi_Pengeluaran`.
3. Buka terminal melalui menu Terminal → New Terminal.
4. Pastikan terminal berada di dalam folder utama proyek, yaitu `Aplikasi_Pengeluaran`.
5. Ketik perintah berikut:


   python main.py


6. Tekan Enter untuk menjalankan program.
7. Setelah program berjalan, menu utama aplikasi akan ditampilkan.

### C. Menggunakan Fitur Aplikasi ###

1. Melihat Daftar Pengeluaran

- Pilih menu nomor 1.
- Program akan menampilkan seluruh data pengeluaran yang tersimpan.
- Data yang ditampilkan meliputi ID, nama pengeluaran, kategori, dan jumlah pengeluaran.

2. Mencari Pengeluaran Berdasarkan Nama

- Pilih menu nomor 2.
- Masukkan kata kunci nama pengeluaran yang ingin dicari.
- Program akan menampilkan data yang sesuai dengan kata kunci tersebut.
- Jika kata kunci tidak diisi, program akan menampilkan pesan bahwa kata kunci pencarian tidak boleh kosong.

3. Memfilter Pengeluaran Berdasarkan Kategori

- Pilih menu nomor 3.
- Masukkan kategori pengeluaran yang ingin ditampilkan.
- Program akan menampilkan data berdasarkan kategori yang dimasukkan.
- Jika kategori tidak diisi, program akan menampilkan pesan bahwa kategori tidak boleh kosong.

4. Menghitung Total Seluruh Pengeluaran

- Pilih menu nomor 4.
- Program akan menghitung seluruh jumlah pengeluaran yang tersimpan.
- Hasil perhitungan total pengeluaran akan ditampilkan pada terminal.

5. Menambahkan Data Pengeluaran Baru

- Pilih menu nomor 5.
- Masukkan nama pengeluaran.
- Masukkan kategori pengeluaran.
- Masukkan jumlah pengeluaran.
- Program akan menambahkan data baru ke dalam daftar pengeluaran dan memberikan ID untuk data tersebut.
- Data yang berhasil ditambahkan akan disimpan ke dalam file penyimpanan aplikasi.

6. Menghapus Data Pengeluaran Berdasarkan ID

- Pilih menu nomor 6.
- Masukkan ID dari data pengeluaran yang ingin dihapus.
- Program akan mencari data berdasarkan ID tersebut.
- Jika ID ditemukan, data akan dihapus dari daftar pengeluaran dan perubahan disimpan.
- Jika ID tidak valid, program akan menampilkan pesan kesalahan.

7. Melihat Rekapitulasi Pengeluaran per Kategori

- Pilih menu nomor 7.
- Program akan mengelompokkan data pengeluaran berdasarkan kategori.
- Selanjutnya, program menampilkan total pengeluaran dari setiap kategori.

### D. Penyimpanan Data ###

Aplikasi menggunakan dua format file untuk menyimpan data, yaitu CSV dan JSON. Kedua file tersebut berada di dalam folder `data/`.

- `pengeluaran.csv`: menyimpan data pengeluaran dalam format CSV.
- `pengeluaran.json`: menyimpan data pengeluaran dalam format JSON.

Ketika data pengeluaran ditambahkan atau dihapus, perubahan akan disimpan melalui mekanisme penyimpanan aplikasi. Data tersebut dapat dibaca kembali ketika aplikasi dijalankan.

### E. Menangani Kesalahan Input ###

Aplikasi memiliki validasi dan penanganan kesalahan untuk beberapa kondisi, antara lain:

- Kata kunci pencarian tidak boleh kosong.
- Kategori tidak boleh kosong.
- Jumlah pengeluaran harus berupa angka.
- ID harus berupa angka.
- Kesalahan saat membaca atau menyimpan file CSV dan JSON ditangani menggunakan mekanisme exception handling.

Dengan adanya validasi tersebut, pengguna dapat mengetahui kesalahan input melalui pesan yang ditampilkan pada terminal.

Referensi dan Bantuan AI

1. Sumber Referensi

Python Documentation: https://docs.python.org/3/

Python CSV Documentation: https://docs.python.org/3/library/csv.html

Python JSON Documentation: https://docs.python.org/3/library/json.html

2. Library dan Modul

Aplikasi menggunakan modul bawaan Python (Standard Library):

csv: untuk membaca dan menyimpan data CSV.

json: untuk membaca dan menyimpan data JSON.

os: untuk mengelola folder dan memeriksa keberadaan file.

Aplikasi tidak menggunakan library eksternal.

3. Bantuan AI

Pengembangan aplikasi ini menggunakan bantuan ChatGPT dari OpenAI sebagai alat bantuan untuk memahami struktur program, memperbaiki program dan penyusunan laporan. 