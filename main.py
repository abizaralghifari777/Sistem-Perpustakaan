import os
import auth
import admin
import pengunjung
import database


def clear():
    os.system("cls" if os.name == "nt" else "clear")


def pause():
    input("\nTekan ENTER untuk melanjutkan...")


def garis():
    print("=" * 60)


# Membuat database jika belum ada
database.buat_database()
auth.buat_database_admin()


def login_admin():
    clear()

    garis()
    print("LOGIN ADMIN")
    garis()

    username = input("Username : ").strip()
    password = input("Password : ").strip()

    if auth.login(username, password):
        print("\nLogin berhasil.")
        pause()
        clear()
        admin.menu_admin()
    else:
        print("\nUsername atau Password salah.")
        pause()


def menu_utama():

    while True:

        clear()

        garis()
        print("      SISTEM PERPUSTAKAAN SEKOLAH")
        garis()

        print("1. Login Admin")
        print("2. Pengunjung")
        print("3. Keluar")

        pilihan = input("\nPilih Menu : ")

        if pilihan == "1":
            login_admin()

        elif pilihan == "2":
            clear()
            pengunjung.menu_pengunjung()

        elif pilihan == "3":
            clear()
            print("====================================")
            print("Terima kasih telah menggunakan")
            print("Sistem Perpustakaan Sekolah")
            print("====================================")
            break

        else:
            print("\nMenu tidak tersedia.")
            pause()


if __name__ == "__main__":
    menu_utama()