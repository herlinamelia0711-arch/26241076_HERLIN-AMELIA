# ========================================================
# TUGAS UAS PEMROGRAMAN DASAR PTI
# Nama : Herlin Amelia
# NIM  : 26241076
# ========================================================

# 1. VARIABEL
syarat_nilai = 70
syarat_kehadiran = 80

# 2. INPUT DATA DARI PENGGUNA
print("========== INPUT DATA MAHASISWA ==========")
nama = input("Masukkan nama lengkap   : ")
nim = input("Masukkan NIM            : ")
prodi = input("Masukkan Program Studi  : ")
nilai = float(input("Masukkan nilai akhir    : "))
kehadiran = float(input("Masukkan kehadiran (%)  : "))

# Mengambil dua digit terakhir dan digit terakhir NIM
dua_digit = nim[-2:]
angka1 = int(dua_digit)
digit = int(input("Digit terakhir NIM      : "))
angka2 = digit + 1

# 3. OPERASI ARITMATIKA
penjumlahan = angka1 + angka2
pengurangan = angka1 - angka2
perkalian = angka1 * angka2
pembagian = angka1 / angka2
floor_division = angka1 // angka2
modulus = angka1 % angka2
perpangkatan = angka1 ** angka2

# 4. KOMPARASI
lebih_besar = angka1 > angka2
lebih_kecil = angka1 < angka2
sama_dengan = angka1 == angka2
tidak_sama = angka1 != angka2
lebih_besar_sama = angka1 >= angka2
lebih_kecil_sama = angka1 <= angka2

# 5. LOGIKA BOOLEAN
kondisi1 = nilai >= syarat_nilai
kondisi2 = kehadiran >= syarat_kehadiran
logika_not = not kondisi1
logika_and = kondisi1 and kondisi2
logika_or = kondisi1 or kondisi2
logika_xor = kondisi1 ^ kondisi2

# 6. IF, ELSE, DAN ELIF
if nilai >= 85:
    huruf = "A"
elif nilai >= 70:
    huruf = "B"
elif nilai >= 55:
    huruf = "C"
else:
    huruf = "D"

if nilai >= syarat_nilai and kehadiran >= syarat_kehadiran:
    status = "Lulus"
else:
    status = "Tidak Lulus"

if angka1 % 2 == 0:
    jenis_nim = "Genap"
else:
    jenis_nim = "Ganjil"

# ================= OUTPUT =================
print("--- 1. HASIL VARIABEL ---")
print("Syarat Nilai Minimum     :", syarat_nilai)
print("Syarat Kehadiran Minimum :", str(syarat_kehadiran) + "%")

print("--- 2. HASIL INPUT PENGGUNA ---")
print("Nama          :", nama.title())
print("NIM           :", nim)
print("Program Studi :", prodi)
print("Nilai Akhir   :", nilai)
print("Kehadiran     :", str(kehadiran) + "%")

print("--- 3. HASIL OPERASI ARITMATIKA ---")
print("Angka 1 (2 digit akhir NIM) :", angka1)
print("Angka 2 (digit akhir + 1)   :", angka2)
print("penjumlahan    :", penjumlahan)
print("pengurangan    :", pengurangan)
print("perkalian      :", perkalian)
print("pembagian      :", pembagian)
print("floor division :", floor_division)
print("modulus        :", modulus)
print("perpangkatan   :", perpangkatan)

print("--- 4. HASIL KOMPARASI ---")
print("Angka 1 > Angka 2  :", lebih_besar)
print("Angka 1 < Angka 2  :", lebih_kecil)
print("Angka 1 == Angka 2 :", sama_dengan)
print("Angka 1 != Angka 2 :", tidak_sama)
print("Angka 1 >= Angka 2 :", lebih_besar_sama)
print("Angka 1 <= Angka 2 :", lebih_kecil_sama)

print("--- 5. HASIL LOGIKA BOOLEAN ---")
print("Kondisi 1 (Nilai >= 70)     :", kondisi1)
print("Kondisi 2 (Kehadiran >= 80) :", kondisi2)
print("NOT :", logika_not)
print("AND :", logika_and)
print("OR  :", logika_or)
print("XOR :", logika_xor)

print("--- 6. HASIL IF, ELSE, DAN ELIF ---")
print("Nilai Huruf :", huruf)
print("Status      :", status)
print("Jenis Angka (digit akhir NIM) :", jenis_nim)
print("===================================")

