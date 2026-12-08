#nama: Try Yannuar Siunga
#nim: 22615006

data = [
    ("Dinda", 100, 90),
    ("Eko", 60, 70),
    ("Fani", 85, 75)
]

# Inisialisasi total nilai
total = 0

# Header tabel
print("=" * 65)
print("                 REKAP NILAI PRAKTIKUM")
print("=" * 65)
print(f"{'Nama':<15}{'Tugas':>10}{'Kuis':>10}{'Nilai Akhir':>15}")
print("-" * 65)

# Memproses data menggunakan satu loop
for nama, tugas, kuis in data:
    # Validasi nilai
    assert 0 <= tugas <= 100 and 0 <= kuis <= 100, \
        "Nilai harus berada pada rentang 0 sampai 100"

    # Merapikan nama
    nama = " ".join(nama.split()).title()

    # Menghitung nilai akhir
    akhir = (0.60 * tugas) + (0.40 * kuis)

    # Menghitung total nilai akhir
    total += akhir

    # Menampilkan hasil
    print(f"{nama:<15}{tugas:>10.2f}{kuis:>10.2f}{akhir:>15.2f}")

# Menghitung rata-rata kelas
rata = total / len(data)

print("-" * 65)
print(f"{'Rata-rata kelas':<35}{rata:>15.2f}")
print("=" * 65)