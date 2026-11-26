
import csv
import json
import os


data_pengeluaran = [
    {"id": 1, "nama": "Makan", "kategori": "Konsumsi", "jumlah": 15000},
    {"id": 2, "nama": "Bensin", "kategori": "Transportasi", "jumlah": 20000},
    {"id": 3, "nama": "Kopi", "kategori": "Konsumsi", "jumlah": 12000},
    {"id": 4, "nama": "Internet", "kategori": "Tagihan", "jumlah": 50000},
    {"id": 5, "nama": "Parkir", "kategori": "Transportasi", "jumlah": 5000}
]


def hitung_total(data):
    """
    Menghitung total seluruh pengeluaran.

    Parameter:
        data: Daftar data pengeluaran.

    Return:
        Total seluruh jumlah pengeluaran dalam bentuk integer.
    """
    return sum(item["jumlah"] for item in data)


def ambil_kategori(data):
    """
    Mengambil kategori pengeluaran yang unik.

    Parameter:
        data: Daftar data pengeluaran.

    Return:
        Set yang berisi kategori pengeluaran.
    """
    return {item["kategori"] for item in data}


def tampilkan_data(data):
    """
    Menampilkan seluruh data pengeluaran.

    Parameter:
        data: Daftar data pengeluaran.

    Return:
        None. Fungsi hanya menampilkan data ke terminal.
    """
    if not data:
        print("Belum ada data pengeluaran.")
        return

    print("\n=== DAFTAR PENGELUARAN ===")

    for item in data:
        print(
            f"ID: {item['id']} | "
            f"Nama: {item['nama']} | "
            f"Kategori: {item['kategori']} | "
            f"Jumlah: Rp{item['jumlah']:,}".replace(",", ".")
        )


def cari_pengeluaran(data, kata_kunci):
    """
    Mencari pengeluaran berdasarkan nama.

    Parameter:
        data: Daftar data pengeluaran.
        kata_kunci: Kata yang digunakan untuk pencarian.

    Return:
        List berisi data pengeluaran yang sesuai dengan kata kunci.
    """
    return [
        item for item in data
        if kata_kunci.lower() in item["nama"].lower()
    ]


def filter_kategori(data, kategori):
    """
    Memfilter pengeluaran berdasarkan kategori.

    Parameter:
        data: Daftar data pengeluaran.
        kategori: Nama kategori yang ingin dicari.

    Return:
        List berisi data pengeluaran sesuai kategori.
    """
    return [
        item for item in data
        if item["kategori"].lower() == kategori.lower()
    ]


def tambah_pengeluaran(data, nama, kategori, jumlah):
    """
    Menambahkan data pengeluaran baru ke dalam daftar.

    Parameter:
        data: Daftar data pengeluaran.
        nama: Nama pengeluaran baru.
        kategori: Kategori pengeluaran baru.
        jumlah: Jumlah biaya pengeluaran.

    Return:
        None. Data baru langsung ditambahkan ke dalam list.
    """
    id_baru = max(
        (item["id"] for item in data),
        default=0
    ) + 1

    data.append({
        "id": id_baru,
        "nama": nama,
        "kategori": kategori,
        "jumlah": jumlah
    })


def hapus_pengeluaran(data, id_pengeluaran):
    """
    Menghapus data pengeluaran berdasarkan ID.

    Parameter:
        data: Daftar data pengeluaran.
        id_pengeluaran: ID data yang ingin dihapus.

    Return:
        Dictionary data yang berhasil dihapus,
        atau None jika ID tidak ditemukan.
    """
    for item in data:
        if item["id"] == id_pengeluaran:
            data.remove(item)
            return item

    return None


def rekap_kategori(data):
    """
    Menghitung total pengeluaran untuk setiap kategori.

    Parameter:
        data: Daftar data pengeluaran.

    Return:
        Dictionary berisi nama kategori dan total pengeluarannya.
    """
    rekap = {}

    for item in data:
        kategori = item["kategori"]

        if kategori not in rekap:
            rekap[kategori] = 0

        rekap[kategori] += item["jumlah"]

    return rekap


def simpan_csv(data):
    """
    Menyimpan data pengeluaran ke dalam file CSV.

    Parameter:
        data: Daftar data pengeluaran yang akan disimpan.

    Return:
        True jika berhasil, False jika terjadi kesalahan.
    """
    try:
        os.makedirs("data", exist_ok=True)

        with open(
            "data/pengeluaran.csv",
            "w",
            newline="",
            encoding="utf-8"
        ) as file:
            kolom = ["id", "nama", "kategori", "jumlah"]
            writer = csv.DictWriter(file, fieldnames=kolom)
            writer.writeheader()
            writer.writerows(data)

        print("Data CSV berhasil disimpan.")
        return True

    except (OSError, csv.Error, TypeError, ValueError) as error:
        print(f"Terjadi kesalahan saat menyimpan CSV: {error}")
        return False


def baca_csv():
    """
    Membaca data pengeluaran dari file CSV.

    Parameter:
        Tidak ada.

    Return:
        List berisi data pengeluaran.
        Mengembalikan list kosong jika file tidak ditemukan
        atau terjadi kesalahan pembacaan.
    """
    if not os.path.exists("data/pengeluaran.csv"):
        return []

    try:
        with open(
            "data/pengeluaran.csv",
            "r",
            newline="",
            encoding="utf-8"
        ) as file:
            reader = csv.DictReader(file)
            kolom = {"id", "nama", "kategori", "jumlah"}

            if not kolom.issubset(reader.fieldnames or []):
                raise ValueError("Kolom CSV tidak sesuai.")

            data = []

            for item in reader:
                data.append({
                    "id": int(item["id"]),
                    "nama": item["nama"],
                    "kategori": item["kategori"],
                    "jumlah": int(item["jumlah"])
                })

        return data

    except (ValueError, KeyError, TypeError, csv.Error, OSError) as error:
        print(f"Terjadi kesalahan saat membaca CSV: {error}")
        return []


def simpan_json(data):
    """
    Menyimpan data pengeluaran ke dalam file JSON.

    Parameter:
        data: Daftar data pengeluaran yang akan disimpan.

    Return:
        True jika berhasil, False jika terjadi kesalahan.
    """
    try:
        os.makedirs("data", exist_ok=True)

        with open(
            "data/pengeluaran.json",
            "w",
            encoding="utf-8"
        ) as file:
            json.dump(data, file, indent=4, ensure_ascii=False)

        print("Data JSON berhasil disimpan.")
        return True

    except (OSError, TypeError, ValueError) as error:
        print(f"Terjadi kesalahan saat menyimpan JSON: {error}")
        return False


def baca_json():
    """
    Membaca dan memvalidasi data pengeluaran dari file JSON.

    Parameter:
        Tidak ada.

    Return:
        List berisi data pengeluaran.
        Mengembalikan list kosong jika file tidak ditemukan
        atau terjadi kesalahan pembacaan.
    """
    if not os.path.exists("data/pengeluaran.json"):
        return []

    try:
        with open(
            "data/pengeluaran.json",
            "r",
            encoding="utf-8"
        ) as file:
            data = json.load(file)

        if not isinstance(data, list):
            raise ValueError("Format JSON harus berupa daftar data.")

        for item in data:
            if not isinstance(item, dict):
                raise ValueError("Format data JSON tidak sesuai.")

            item["id"] = int(item["id"])
            item["jumlah"] = int(item["jumlah"])

            if not isinstance(item["nama"], str):
                raise ValueError("Nama pengeluaran harus berupa teks.")

            if not isinstance(item["kategori"], str):
                raise ValueError("Kategori harus berupa teks.")

        return data

    except (
        ValueError,
        KeyError,
        TypeError,
        json.JSONDecodeError,
        OSError
    ) as error:
        print(f"Terjadi kesalahan saat membaca JSON: {error}")
        return []
