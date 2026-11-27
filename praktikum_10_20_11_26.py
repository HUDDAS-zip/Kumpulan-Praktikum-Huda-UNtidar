#hai
#fungsi

# def hello_world(nama):   #fungsi hello world menerima   
#     print(f"Selamat datang di Dunia, {nama}")

# hello_world("yusup")


# def tambah(angkaSatu, angkaDua):   # fungsi tambah   
#     hasil = angkaSatu / angkaDua
#     print(f'{angkaSatu} / {angkaDua} = {hasil}')

# tambah (2,8)

# def dataMahasigma(namaPeserta):
#      data_peserta = namaPeserta.copy()   
#      for peserta in data_peserta:     
#         print(f"Selamat datang {peserta}") 
    
# kumpulan_mahasiswa = ["Brody", "Tempe", "Jhonson"]

# dataMahasigma(kumpulan_mahasiswa)

# print (nama_function)s
# def nama_fun(defin):
#     hasil = (p * l)

# def kuadrat(input_angka = "kosong"):
#     output_kuadrat = input_angka * 2 
#     return output_kuadrat

# # y =
# print(kuadrat())
# # print(y)
# # print(kuadrat(6))  
# # z = 10 + kuadrat(7) 
# # print(z)  
# # def fungsi_tambah(angka_1, angka_2):  
# #      # fungsi return dengan multi input   
# #     return angka_1 + angka_2  
# # a = fungsi_tambah(10, 8) 
# # print(a) 

# Buatlah program dengan input dan fungsi untuk menghitung: 
# a. Luas persegi panjang 
# b. Volume persegi panjang 
# c. Luas lingkaran
# d. Volume bola

# panjang = float(input("masukkan panjang"))
# lebar = float (input("masukkan lebar"))
# tinggi = float(input("masukkan tinggi")) 

# def luasPersegiPanjang(panjang,lebar):
#     luas = panjang * lebar
#     return luas

# def volumePersegiPanjang(luas, tinggi):
#     volume = luas * tinggi
#     return volume


# luasPersegiPanjang(panjang, lebar)
# volumePersegiPanjang (luas,tinggi)


## --- LATIHAN FUNGSI ---
## Menghitung luas persegi panjang, volume persegi panjang (balok),
## luas lingkaran, dan volume bola

# a. Fungsi luas persegi panjang
def luas_persegi_panjang(panjang, lebar):
    # fungsi return dengan multi input
    hasil = panjang * lebar
    return hasil

# b. Fungsi volume persegi panjang (balok, karena ada tinggi)
def volume_persegi_panjang(panjang, lebar, tinggi):
    hasil = panjang * lebar * tinggi
    return hasil

# c. Fungsi luas lingkaran (pi memakai default argument)
def luas_lingkaran(jari_jari, pi=3.14):
    hasil = pi * jari_jari ** 2
    return hasil

# d. Fungsi volume bola (pi memakai default argument)
def volume_bola(jari_jari, pi=3.14):
    hasil = 4 / 3 * pi * jari_jari ** 3
    return hasil




# a. Luas persegi panjang
print("=== Luas Persegi Panjang ===")
p = float(input("Masukkan panjang : "))
l = float(input("Masukkan lebar   : "))
luas_pp = luas_persegi_panjang(p, l)
print(f"Luas persegi panjang = {luas_pp}")

# b. Volume persegi panjang
print("\n=== Volume Persegi Panjang ===")
p = float(input("Masukkan panjang : "))
l = float(input("Masukkan lebar   : "))
t = float(input("Masukkan tinggi  : "))
volume_pp = volume_persegi_panjang(p, l, t)
print(f"Volume persegi panjang = {volume_pp}")

# c. Luas lingkaran
print("\n=== Luas Lingkaran ===")
r = float(input("Masukkan jari-jari : "))
luas_l = luas_lingkaran(r)
print(f"Luas lingkaran = {luas_l}")

# d. Volume bola
print("\n=== Volume Bola ===")
r = float(input("Masukkan jari-jari : "))
volume_b = volume_bola(r)
print(f"Volume bola = {volume_b}")


