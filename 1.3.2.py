# Program Menentukan Jumlah Hari dalam Suatu Bulan
# Menggunakan perulangan while

while True:
    tahun = int(input("Masukkan tahun (contoh: 2025): "))
    bulan = int(input("Masukkan bulan (1-12): "))

    # Menentukan jumlah hari berdasarkan bulan
    if bulan in [1, 3, 5, 7, 8, 10, 12]:
        hari = 31
    elif bulan in [4, 6, 9, 11]:
        hari = 30
    elif bulan == 2:
        # Cek tahun kabisat
        if (tahun % 4 == 0 and tahun % 100 != 0) or (tahun % 400 == 0):
            hari = 29
        else:
            hari = 28

    # Menampilkan hasil
    print(f"\nTahun {tahun}, Bulan {bulan} memiliki {hari} hari.")
    break