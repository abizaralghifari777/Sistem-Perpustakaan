import os
import database


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nTekan ENTER untuk melanjutkan...")


def garis():
    print("=" * 60)


def menu_admin():
    """Menu admin minimal (CRUD buku) menggunakan database.py."""
    while True:
        clear()
        garis()
        print("MENU ADMIN - PENGELOLAAN BUKU")
        garis()
        print("1. Tambah Buku")
        print("2. Tampilkan Semua Buku")
        print("3. Cari Buku")
        print("4. Edit Buku")
        print("5. Hapus Buku")
        print("6. Logout")

        pilihan = input("\nPilih Menu : ").strip()

        if pilihan == "1":
            clear()
            garis()
            print("TAMBAH BUKU")
            garis()

            kode = input("Kode : ").strip()
            if not kode:
                print("Kode tidak boleh kosong.")
                pause()
                continue

            # pencegahan duplikat
            if database.kode_sudah_ada(kode):
                print("Kode sudah ada.")
                pause()
                continue

            judul = input("Judul : ").strip()
            penulis = input("Penulis : ").strip()
            kategori = input("Kategori : ").strip()
            rak = input("Rak : ").strip()
            status = input("Status (Tersedia/Dipinjam) : ").strip()

            database.tambah_buku(kode, judul, penulis, kategori, rak, status)
            print("Buku berhasil ditambahkan.")
            pause()

        elif pilihan == "2":
            clear()
            garis()
            df = database.tampilkan_semua()
            if df.empty:
                print("Belum ada data buku.")
            else:
                print(df.to_string(index=False))
            garis()
            pause()

        elif pilihan == "3":
            clear()
            garis()
            keyword = input("Masukkan keyword (kode/judul) : ").strip()
            hasil = database.cari_buku(keyword)
            if hasil.empty:
                print("Tidak ada hasil.")
            else:
                print(hasil.to_string(index=False))
            garis()
            pause()

        elif pilihan == "4":
            clear()
            garis()
            kode = input("Masukkan Kode buku yang akan diedit : ").strip()
            if not kode:
                print("Kode tidak boleh kosong.")
                pause()
                continue

            print("Masukkan data baru:")
            judul = input("Judul : ").strip()
            penulis = input("Penulis : ").strip()
            kategori = input("Kategori : ").strip()
            rak = input("Rak : ").strip()
            status = input("Status : ").strip()

            ok = database.edit_buku(kode, judul, penulis, kategori, rak, status)
            if ok:
                print("Buku berhasil diubah.")
            else:
                print("Kode buku tidak ditemukan.")
            pause()

        elif pilihan == "5":
            clear()
            garis()
            kode = input("Masukkan Kode buku yang akan dihapus : ").strip()
            if not kode:
                print("Kode tidak boleh kosong.")
                pause()
                continue

            ok = database.hapus_buku(kode)
            if ok:
                print("Buku berhasil dihapus.")
            else:
                print("Kode buku tidak ditemukan.")
            pause()

        elif pilihan == "6":
            return
        else:
            print("Menu tidak tersedia.")
            pause()

