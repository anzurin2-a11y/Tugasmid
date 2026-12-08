#nama: Try Yannuar Siunga
#nim: 22615006

nama = input("Nama  : ")
nim = input("NIM   : ")
kelas = input("Kelas : ")

nama = nama.strip().title()
kelas = kelas.strip().upper()

if len(nim) < 3 or " " in nim:
    print("NIM tidak valid: minimal 3 karakter dan tanpa spasi.")
else:
    kode = kelas + "-" + nim[-3:]

    print("=== KARTU PESERTA PRAKTIKUM ===")
    print(f"{'Nama':<12}: {nama}")
    print(f"{'NIM':<12}: {nim}")
    print(f"{'Kelas':<12}: {kelas}")
    print(f"{'Kode Peserta':<12}: {kode}")