# =========================================
# SISTEM PENGOLAHAN NILAI MAHASISWA
# =========================================

# Fungsi input data mahasiswa
def input_data():
    data_mahasiswa = []

    jumlah = int(input("Masukkan jumlah mahasiswa: "))

    for i in range(jumlah):
        print(f"\nData Mahasiswa ke-{i+1}")

        nama = input("Nama Mahasiswa : ")
        tugas = float(input("Nilai Tugas   : "))
        uts = float(input("Nilai UTS     : "))
        uas = float(input("Nilai UAS     : "))

        mahasiswa = {
            "nama": nama,
            "tugas": tugas,
            "uts": uts,
            "uas": uas
        }

        data_mahasiswa.append(mahasiswa)

    return data_mahasiswa


# Fungsi menghitung nilai akhir
def hitung_nilai(data):
    for mhs in data:
        nilai_akhir = (
            (0.30 * mhs["tugas"]) +
            (0.35 * mhs["uts"]) +
            (0.35 * mhs["uas"])
        )

        mhs["akhir"] = nilai_akhir


# Fungsi bubble sort
def bubble_sort(data):
    n = len(data)

    for i in range(n):
        for j in range(0, n - i - 1):

            if data[j]["akhir"] < data[j + 1]["akhir"]:
                data[j], data[j + 1] = data[j + 1], data[j]


# Fungsi linear search
def linear_search(data, cari_nilai):
    hasil = []

    for mhs in data:
        if mhs["akhir"] >= cari_nilai:
            hasil.append(mhs)

    return hasil


# Fungsi menampilkan data
def tampilkan_data(data):
    print("\n==============================================")
    print("        DATA NILAI MAHASISWA")
    print("==============================================")
    print("No  Nama        Tugas   UTS   UAS   Akhir")

    no = 1
    for mhs in data:
        print(f"{no:<3} {mhs['nama']:<10} "
              f"{mhs['tugas']:<7} "
              f"{mhs['uts']:<5} "
              f"{mhs['uas']:<5} "
              f"{mhs['akhir']:.2f}")
        no += 1


# Program utama
data_mahasiswa = input_data()

hitung_nilai(data_mahasiswa)

bubble_sort(data_mahasiswa)

tampilkan_data(data_mahasiswa)

# Pencarian nilai
cari = float(input("\nCari mahasiswa dengan nilai akhir minimal: "))

hasil_pencarian = linear_search(data_mahasiswa, cari)

print("\nHasil Pencarian:")
if len(hasil_pencarian) > 0:
    tampilkan_data(hasil_pencarian)
else:
    print("Data tidak ditemukan")