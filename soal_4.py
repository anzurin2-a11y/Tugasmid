#nama: Try Yannuar Siunga
#nim: 22615006

# Input antrean awal
nama_antrean = input("Masukkan nama antrean (pisahkan dengan koma): ")
antrean = [nama.strip().title() for nama in nama_antrean.split(",")]

# Input nama baru dan prioritas
nama_baru = input("Masukkan nama baru      : ").strip().title()
nama_prioritas = input("Masukkan nama prioritas : ").strip().title()

# Menambahkan nama baru di belakang
antrean.append(nama_baru)

# Menyisipkan nama prioritas di depan
antrean.insert(0, nama_prioritas)

# Melayani orang pertama
dilayani = antrean.pop(0)

# Menampilkan hasil
print("\n" + "=" * 45)
print("       ANTREAN KONSULTASI MAHASISWA")
print("=" * 45)
print(f"{'Nama dilayani':<20}: {dilayani}")
print(f"{'Sisa antrean':<20}: {antrean}")
print(f"{'Jumlah tersisa':<20}: {len(antrean)}")
print(f"{'Dua terdepan':<20}: {antrean[:2]}")
print("=" * 45)