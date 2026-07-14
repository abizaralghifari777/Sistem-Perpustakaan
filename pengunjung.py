import os
import database


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nTekan ENTER untuk melanjutkan...")


def garis():
    print("=" * 60)


def menu_pengunjung():
    while True:
        clear()
        garis()
        print("MENU PENGUNJUNG - PERPUSTAKAAN")
        garis()
        print("1. Tampilkan Semua Buku")
        print("2. Cari Buku")
        print("3. Kembali")

        pilihan = input("\nPilih Menu : ").strip()

        if pilihan == "1":
            clear()
            garis()
            df = database.tampilkan_semua()
            if df.empty:
                print("Belum ada data buku.")
            else:
                print(df.to_string(index=False))
            garis()
            pause()

        elif pilihan == "2":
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

        elif pilihan == "3":
            return
        else:
            print("Menu tidak tersedia.")
            pause()

