import os
import pandas as pd

DATABASE = "database_buku.xlsx"

KOLOM = [
    "Kode",
    "Judul",
    "Penulis",
    "Kategori",
    "Rak",
    "Status"
]


def buat_database():
    """
    Membuat database Excel jika belum ada.
    """

    if not os.path.exists(DATABASE):
        df = pd.DataFrame(columns=KOLOM)
        df.to_excel(DATABASE, index=False)


def baca_database():
    """
    Mengembalikan seluruh data buku.
    """

    buat_database()

    return pd.read_excel(DATABASE)


def simpan_database(df):
    """
    Menyimpan DataFrame ke Excel.
    """

    df.to_excel(DATABASE, index=False)


def kode_sudah_ada(kode):
    """
    Mengecek apakah kode buku sudah digunakan.
    """

    df = baca_database()

    return kode.upper() in df["Kode"].astype(str).str.upper().values


def tambah_buku(kode, judul, penulis, kategori, rak, status):
    """
    Menambah data buku.
    """

    df = baca_database()

    data_baru = pd.DataFrame({
        "Kode": [kode.upper()],
        "Judul": [judul],
        "Penulis": [penulis],
        "Kategori": [kategori],
        "Rak": [rak.upper()],
        "Status": [status]
    })

    df = pd.concat([df, data_baru], ignore_index=True)

    simpan_database(df)


def cari_buku(keyword):
    """
    Mencari berdasarkan kode atau judul.
    """

    df = baca_database()

    keyword = str(keyword).lower()

    hasil = df[
        df["Kode"].astype(str).str.lower().str.contains(keyword) |
        df["Judul"].astype(str).str.lower().str.contains(keyword)
    ]

    return hasil


def edit_buku(kode, judul, penulis, kategori, rak, status):
    """
    Mengedit data buku.
    """

    df = baca_database()

    index = df[df["Kode"].astype(str).str.upper() == kode.upper()].index

    if len(index) == 0:
        return False

    i = index[0]

    df.loc[i, "Judul"] = judul
    df.loc[i, "Penulis"] = penulis
    df.loc[i, "Kategori"] = kategori
    df.loc[i, "Rak"] = rak
    df.loc[i, "Status"] = status

    simpan_database(df)

    return True


def hapus_buku(kode):
    """
    Menghapus buku berdasarkan kode.
    """

    df = baca_database()

    jumlah_awal = len(df)

    df = df[df["Kode"].astype(str).str.upper() != kode.upper()]

    simpan_database(df)

    return len(df) != jumlah_awal


def tampilkan_semua():
    """
    Mengembalikan seluruh data buku.
    """

    return baca_database()


def jumlah_buku():
    """
    Menghitung jumlah buku.
    """

    return len(baca_database())