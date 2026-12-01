from tambah import tambah
from kurang import kurang
from kali import kali
from bagi import bagi

menu = {"1": tambah, "2": kurang, "3": kali, "4": bagi}

while True:
    print("\n1. Tambah  2. Kurang  3. Kali  4. Bagi  0. Keluar")
    pilihan = input("Pilih: ")
    if pilihan == "0":
        break
    if pilihan not in menu:
        print("Pilihan tidak valid.")
        continue
    try:
        a = float(input("Angka pertama: "))
        b = float(input("Angka kedua: "))
    except ValueError:
        print("Masukkan angka yang benar.")
        continue
    print("Hasil:", menu[pilihan](a, b))
