# Persegi
sisi = float(input("Masukkan panjang sisi persegi: "))
keliling_persegi = 4 * sisi
luas_persegi = sisi * sisi
print("Keliling persegi:", keliling_persegi)
print("Luas persegi:", luas_persegi)

# Persegi Panjang
p = float(input("Masukkan panjang persegi panjang: "))
l = float(input("Masukkan lebar persegi panjang: "))
keliling_pp = 2 * (p + l)
luas_pp = p * l
print("Keliling persegi panjang:", keliling_pp)
print("Luas persegi panjang:", luas_pp)

# Trapesium
a = float(input("Masukkan sisi atas trapesium: "))
b = float(input("Masukkan sisi bawah trapesium: "))
c = float(input("Masukkan sisi miring kiri: "))
d = float(input("Masukkan sisi miring kanan: "))
t = float(input("Masukkan tinggi trapesium: "))
keliling_trapesium = a + b + c + d
luas_trapesium = ((a + b) * t) / 2
print("Keliling trapesium:", keliling_trapesium)
print("Luas trapesium:", luas_trapesium)
