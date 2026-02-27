import math

# Tabung
r = float(input("Masukkan jari-jari tabung: "))
t = float(input("Masukkan tinggi tabung: "))
volume_tabung = math.pi * r**2 * t
print("Volume tabung:", volume_tabung)

# Balok
p = float(input("Masukkan panjang balok: "))
l = float(input("Masukkan lebar balok: "))
t = float(input("Masukkan tinggi balok: "))
volume_balok = p * l * t
print("Volume balok:", volume_balok)
