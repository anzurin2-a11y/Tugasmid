#nama: Try Yannuar Siunga
#nim : 22615006

nama_awal = input("Masukkan peserta awal (pisahkan dengan koma): ")
peserta_awal = [nama.strip().title() for nama in nama_awal.split(",")]

# Input peserta baru
peserta_baru = input("Masukkan peserta baru: ").strip().title()

# Menyusun teks awal
teks_awal = "\n".join(peserta_awal) + "\n"

# Menulis peserta awal
with open("peserta_praktikum.txt", "w", encoding="utf-8") as file:
    file.write(teks_awal)

# Menambahkan peserta baru
with open("peserta_praktikum.txt", "a", encoding="utf-8") as file:
    file.write(peserta_baru + "\n")

# Membaca isi file
with open("peserta_praktikum.txt", "r", encoding="utf-8") as file:
    isi_file = file.read()

# Menampilkan hasil
print("\n" + "=" * 40)
print("       ARSIP PESERTA PRAKTIKUM")
print("=" * 40)
print(isi_file, end="")
print("=" * 40)