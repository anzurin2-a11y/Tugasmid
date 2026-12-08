#nama: Try Yannuar Siunga
#nim: 22615006

nama = " ".join(input("Masukkan nama paket  : ").split()).title()
harga = float(input("Masukkan harga paket : "))
jumlah = int(input("Masukkan jumlah beli  : "))

# Menyimpan data produk dalam tuple
produk = (nama, harga)

# Validasi
assert harga >= 0, "Harga tidak boleh negatif"
assert jumlah > 0, "Jumlah harus positif"

# Mengambil data tuple
nama, harga = produk

# Menghitung subtotal
subtotal = harga * jumlah

# Menghitung diskon
if subtotal >= 150000:
    diskon = subtotal * 0.10
else:
    diskon = 0

# Menghitung total pembayaran
bayar = subtotal - diskon

# Menampilkan nota
print("\n" + "=" * 45)
print("             NOTA PEMBELIAN")
print("=" * 45)
print(f"{'Nama Paket':<20}: {nama}")
print(f"{'Jumlah':<20}: {jumlah:>12}")
print(f"{'Harga':<20}: Rp{harga:>12,.2f}")
print("-" * 45)
print(f"{'Subtotal':<20}: Rp{subtotal:>12,.2f}")
print(f"{'Diskon':<20}: Rp{diskon:>12,.2f}")
print("=" * 45)
print(f"{'Total Bayar':<20}: Rp{bayar:>12,.2f}")
print("=" * 45)