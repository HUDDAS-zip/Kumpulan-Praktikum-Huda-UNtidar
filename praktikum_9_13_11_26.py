
# import datetime 
# mahasiswa1 = {
#  'nama':'Ucup Surya', 
#  'nim' :'19022001', 
#  'sks_lulus':130,
#  'beasiswa':False,
#  'lahir':datetime.datetime(2001,4,10) # tahun, tanggal, bulan 
# }  

# mahasiswa2 = { 
#  'nama':'Rifat baru', 
#  'nim' :'19022002', 
#  'sks_lulus':140,
#  'beasiswa':True, 
#  'lahir':datetime.datetime(2002,10,10) # tahun, tanggal, bulan 
# }  


# mahasiswa3 = { 
#  'nama':'Huda nur hudda', 
#  'nim' :'19022003', 
#  'sks_lulus':100,
#  'beasiswa':True, 
#  'lahir':datetime.datetime(2007,12,25) # tahun, tanggal, bulan 
# }
  
# data_mahasiswa = { 
#  'MAH001':mahasiswa1, 
#  'MAH002':mahasiswa2, 
#  'MAH003':mahasiswa3 
# } 
 
# print(f"{'KEY':<6} {'Nama':<17} {'SKS':<3} {'Beasiswa':<9} {'Lahir':<10}") 
# print('-'*55) 

# for mahasiswa in data_mahasiswa:
#     KEY = mahasiswa
#     NAMA = data_mahasiswa [KEY] ['nama']
#     NIM = data_mahasiswa [KEY] ['nim']
#     SKS = data_mahasiswa [KEY] ['sks_lulus']
#     BEASISWA = data_mahasiswa [KEY] ['beasiswa']
#     LAHIR = data_mahasiswa [KEY] ['lahir'].strftime("%x")
#     print (f"{KEY:<6} {NAMA:<17} {SKS:<3} {BEASISWA:^9} {LAHIR:<10}") 


# import datetime 

 
# # template dict mahasiswa 
# mahasiswa_template = { 
#  'nama':'nama', 
#  'nim':'00000000', 
#  'sks_lulus':0, 
#  'lahir':datetime.datetime(1111,1,11) 
# } 
 
# data_mahasiswa = {} 
 

# print(f"{'SELAMAT DATANG':^20}") 
# print(f"{'DATA MAHASISWA':^20}") 
# print("-"*20) 
 
# mahasiswa = dict.fromkeys(mahasiswa_template.keys()) 
# print (mahasiswa)
# mahasiswa ['nama'] = input('nama mahasiswa:')
# mahasiswa ['nim'] = input ("NIM Mahasiswa:")
# mahasiswa ['sks_lulus'] = int(input("sks Lulus: "))
# TAHUN_LAHIR = int(input("Tahun lahir (YYYY): "))
# BULAN_LAHIR = int(input("Tahun lahir (1-12): "))
# TANGGAL_LAHIR = int(input("Tahun lahir (1-31): "))
# mahasiswa['lahir']


# print (mahasiswa)


# kursi = {
#     ("C", 5): "Huda",
#     ("C", 6): "Yusup",
#     ("D", 5): "Ripet",
# }
# print(kursi[("C", 5)])

import datetime
import os
import string
import random

# Template dictionary buku (mengikuti konsep template di Program 11.3)
buku_template = {
    'judul': 'judul',
    'penulis': 'penulis',
    'tahun': 0,
    'terakhir_pinjam': datetime.datetime(1111, 1, 11),
    'status': 'TERSEDIA'
}

data_buku = {}

while True:
    # os.system("cls") # aktifkan baris ini kalau pakai Windows
    os.system("clear")  # untuk Mac / Linux

    print(f"{'SELAMAT DATANG DI PERPUS':^40}")
    print(f"{'DATA BUKU MAHASIGMA':^40}")
    print("-" * 40)

    # Membuat dictionary baru dari key template
    buku = dict.fromkeys(buku_template.keys())

    buku['judul'] = input("Judul Buku (bukan deathnote): ")
    buku['penulis'] = input("Nama Penulis: ")
    buku['tahun'] = int(input("Tahun Terbit (YYYY): "))

    TAHUN_PINJAM = int(input("Tahun Terakhir Pinjam (YYYY): "))
    BULAN_PINJAM = int(input("Bulan Terakhir Pinjam (1-12): "))
    TANGGAL_PINJAM = int(input("Tanggal Terakhir Pinjam (1-31): "))
    buku['terakhir_pinjam'] = datetime.datetime(TAHUN_PINJAM, BULAN_PINJAM, TANGGAL_PINJAM)

    buku['status'] = input("Status Buku (TERSEDIA / TIDAK): ").upper()

 
    KEY = ''.join((random.choice(string.ascii_uppercase) for i in range(6)))
    data_buku.update({KEY: buku})

    #tabel data buku sesuai format soal
    print(f"\n{'KEYS':<8} {'JUDUL BUKU':<22} {'PENULIS':<16} {'TAHUN TERBIT':<14} {'TERAKHIR PINJAM':<17} {'STATUS':<22}")
    print("-" * 100)

    for buku in data_buku:
        KEY = buku
        JUDUL = data_buku[KEY]['judul']
        PENULIS = data_buku[KEY]['penulis']
        TAHUN = data_buku[KEY]['tahun']
        PINJAM = data_buku[KEY]['terakhir_pinjam'].strftime("%x")
        STATUS = data_buku[KEY]['status']

        if STATUS == "TIDAK":
            STATUS = "TIDAK (Dipinjam bung)"

        print(f"{KEY:<8} {JUDUL:<22} {PENULIS:<16} {TAHUN:<14} {PINJAM:<17} {STATUS:<22}")

    print("\n")
    is_done = input("Mau tambah buku lagi puh? ")
    if is_done.lower() == "n":
        break

print("\n jangan lupa balikin bukunya ya vro!")