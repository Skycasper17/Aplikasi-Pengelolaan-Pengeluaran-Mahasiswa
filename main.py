
from pengeluaran.proses_data import (
    hitung_total,
    ambil_kategori,
    tampilkan_data,
    cari_pengeluaran,
    filter_kategori,
    tambah_pengeluaran,
    hapus_pengeluaran,
    simpan_csv,
    baca_csv,
    simpan_json,
    baca_json,
    rekap_kategori
)

import os

data_pengeluaran = []


def simpan_semua_data():
    """
    Menyimpan seluruh data pengeluaran ke file CSV dan JSON.
    """
    simpan_csv(data_pengeluaran)
    simpan_json(data_pengeluaran)


def jalankan_aplikasi():
    """
    Menjalankan aplikasi dan menampilkan menu utama
    untuk mengelola data pengeluaran mahasiswa.
    """
    if os.path.exists("data/pengeluaran.csv"):
        data = baca_csv()
        data_pengeluaran.clear()
        data_pengeluaran.extend(data)
    elif os.path.exists("data/pengeluaran.json"):
        data = baca_json()
        data_pengeluaran.clear()
        data_pengeluaran.extend(data)

    while True:
        print("\n=== APLIKASI PENGELOLAAN PENGELUARAN MAHASISWA ===")
        print("1. Lihat Data Pengeluaran")
        print("2. Cari Pengeluaran")
        print("3. Filter Kategori")
        print("4. Hitung Total Pengeluaran")
        print("5. Tambah Pengeluaran")
        print("6. Hapus Pengeluaran")
        print("7. Keluar")
        print("8. Rekap Pengeluaran per Kategori")

        pilihan = input("Pilih menu: ").strip()

        if pilihan == "1":
            tampilkan_data(data_pengeluaran)

        elif pilihan == "2":
            kata_kunci = input("Masukkan nama pengeluaran: ").strip()
            if not kata_kunci:
                print("Kata kunci pencarian tidak boleh kosong.")
            else:
                hasil = cari_pengeluaran(data_pengeluaran, kata_kunci)
                tampilkan_data(hasil)

        elif pilihan == "3":
            print("Kategori tersedia:", ambil_kategori(data_pengeluaran))
            kategori = input("Masukkan kategori: ").strip()
            if not kategori:
                print("Kategori tidak boleh kosong.")
            else:
                hasil = filter_kategori(data_pengeluaran, kategori)
                tampilkan_data(hasil)

        elif pilihan == "4":
            total = hitung_total(data_pengeluaran)
            print(f"Total pengeluaran: Rp{total:,}".replace(",", "."))

        elif pilihan == "5":
            nama = input("Nama pengeluaran: ").strip()
            kategori = input("Kategori: ").strip()

            if not nama or not kategori:
                print("Data tidak valid. Nama dan kategori harus diisi.")
            else:
                try:
                    jumlah = int(input("Jumlah pengeluaran: "))
                    if jumlah <= 0:
                        print("Data tidak valid. Jumlah harus lebih dari 0.")
                    else:
                        tambah_pengeluaran(data_pengeluaran, nama, kategori, jumlah)
                        simpan_semua_data()
                        print("Pengeluaran berhasil ditambahkan.")
                except ValueError:
                    print("Jumlah harus berupa angka.")

        elif pilihan == "6":
            try:
                id_pengeluaran = int(input("Masukkan ID yang ingin dihapus: "))
                if id_pengeluaran <= 0:
                    print("ID harus berupa angka positif.")
                else:
                    hasil = hapus_pengeluaran(data_pengeluaran, id_pengeluaran)
                    if hasil is not None:
                        simpan_semua_data()
                        print("Pengeluaran berhasil dihapus.")
                    else:
                        print("ID pengeluaran tidak ditemukan.")
            except ValueError:
                print("ID harus berupa angka.")

        elif pilihan == "7":
            print("Terima kasih telah menggunakan aplikasi.")
            break

        elif pilihan == "8":
            hasil_rekap = rekap_kategori(data_pengeluaran)
            print("\n=== REKAP PENGELUARAN ===")

            if not hasil_rekap:
                print("Belum ada data pengeluaran.")
            else:
                for kategori, total in hasil_rekap.items():
                    print(f"{kategori}: Rp{total:,}".replace(",", "."))

        else:
            print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    jalankan_aplikasi()
