#Nama Program    : Mini Sistem CLI
#Nim             : 301250021
#Nama Pembuat    : Herdy Amar Fadlillah


import os
from LinearSearch  import linear_search
from BinarySearch  import binary_search
from BubbleSort    import bubble_sort
from InsertionSort import insertion_sort


# Data awal (20 elemen)
data = [
    72, 19, 55, 38, 87,
    26, 61, 44, 93, 13,
    80, 37, 66, 51, 29,
    95, 48, 17, 83, 42
]


def clear():
    os.system('cls' if os.name == 'nt' else 'clear')


def tampil():
    print("\nData:", data)


def tambah():
    angka = int(input("Masukkan angka: "))
    data.append(angka)
    print("Data berhasil ditambahkan!")


def menu_bubble():
    hasil = bubble_sort(data)
    print("\nHasil Bubble Sort:")
    print(hasil["hasil"])
    print("Jumlah perbandingan:", hasil["perbandingan"])
    print("Jumlah pertukaran  :", hasil["pertukaran"])


def menu_insertion():
    hasil = insertion_sort(data)
    print("\nHasil Insertion Sort:")
    print(hasil["hasil"])
    print("Jumlah perbandingan:", hasil["perbandingan"])
    print("Jumlah pergeseran  :", hasil["pergeseran"])


def menu_linear():
    tampil()
    target = int(input("\nCari angka: "))
    hasil  = linear_search(data, target)
    if hasil["ditemukan"]:
        print(f"Data ditemukan di indeks {hasil['indeks']}")
    else:
        print("Data tidak ditemukan")
    print("Jumlah langkah:", hasil["langkah"])


def menu_binary():
    arr = sorted(data)
    print("\nData Terurut:", arr)
    target = int(input("\nCari angka: "))
    hasil  = binary_search(arr, target)
    if hasil["ditemukan"]:
        print(f"Data ditemukan di indeks {hasil['indeks']}")
    else:
        print("Data tidak ditemukan")
    print("Jumlah langkah:", hasil["langkah"])


def main():
    while True:
        clear()
        print("MINI SISTEM SEARCHING & SORTING")
        print("Nim              : 301250021")
        print("Nama Pembuat     : Herdy Amar Fadlillah")
        print(" ")
        print("MENU")
        print("1. Tampilkan Data")
        print("2. Tambah Data")
        print("3. Bubble Sort")
        print("4. Insertion Sort")
        print("5. Linear Search")
        print("6. Binary Search")
        print("7. Keluar")

        pilih = input("\nPilih menu: ")

        if   pilih == "1": tampil()
        elif pilih == "2": tambah()
        elif pilih == "3": menu_bubble()
        elif pilih == "4": menu_insertion()
        elif pilih == "5": menu_linear()
        elif pilih == "6": menu_binary()
        elif pilih == "7":
            print("\nProgram selesai")
            break
        else:
            print("\nPilihan tidak valid")

        input("\nTekan Enter untuk lanjut...")


if __name__ == "__main__":
    main()
