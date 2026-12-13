import os

barang = []
riwayat = []

def bersihkan_layar(enter=True):
    if enter:
        input("\nTekan Enter untuk melanjutkan...")
    os.system("cls" if os.name == "nt" else "clear")

# file & laporan (orang 4)

def muat():
    try:
        with open("barang.txt", "r") as f:
            for baris in f:
                if baris.strip() == "":
                    continue
                x = baris.strip().split(";")
                barang.append({"kode": x[0], "nama": x[1], "harga": int(x[2]), "stok": int(x[3])})
    except FileNotFoundError:
        # pertama kali jalan, isi data contoh dulu
        barang.append({"kode": "B01", "nama": "Beras 5kg", "harga": 70000, "stok": 10})
        barang.append({"kode": "B02", "nama": "Minyak Goreng", "harga": 18000, "stok": 4})
        barang.append({"kode": "B03", "nama": "Mie Instan", "harga": 3500, "stok": 50})

    try:
        with open("riwayat.txt", "r") as f:
            for baris in f:
                if baris.strip() == "":
                    continue
                x = baris.strip().split(";")
                riwayat.append((x[0], x[1], x[2], int(x[3]), int(x[4])))
    except FileNotFoundError:
        pass

def simpan():
    with open("barang.txt", "w") as f:
        for b in barang:
            f.write(b["kode"] + ";" + b["nama"] + ";" + str(b["harga"]) + ";" + str(b["stok"]) + "\n")

def catat(jenis, b, jml):
    riwayat.append((jenis, b["kode"], b["nama"], jml, b["harga"]))
    with open("riwayat.txt", "a") as f:
        f.write(jenis + ";" + b["kode"] + ";" + b["nama"] + ";" + str(jml) + ";" + str(b["harga"]) + "\n")

def laporan():
    total = 0
    for b in barang:
        total = total + b["stok"]
    print("\nJumlah jenis barang:", len(barang))
    print("Total stok barang:", total)

    print("\n-- Stok menipis --")
    judul()
    for b in barang:
        if b["stok"] <= 5:
            tampil_satu(b)

    print("\n-- Riwayat transaksi --")
    msk = 0
    klr = 0
    duit = 0
    print("Jenis".ljust(8), "Kode".ljust(8), "Nama Barang".ljust(25), "Jumlah")
    for r in riwayat:
        print(r[0].ljust(8), r[1].ljust(8), r[2][:25].ljust(25), r[3])
        if r[0] == "MASUK":
            msk = msk + r[3]
        else:
            klr = klr + r[3]
            duit = duit + r[3] * r[4]
    print("Total barang masuk:", msk)
    print("Total barang keluar:", klr)
    print("Total penjualan: Rp", duit)

# searching & sorting (orang 3)

# linear search, hasilnya posisi barang di list (-1 kalau gak ada)
def cari(kode):
    for i in range(len(barang)):
        if barang[i]["kode"] == kode:
            return i
    return -1

def cari_barang():
    kata = input("Masukkan kode atau nama barang: ").lower()
    if kata == "":
        return
    ketemu = False
    for b in barang:
        if kata == b["kode"].lower() or kata in b["nama"].lower():
            if ketemu == False:
                judul()
            tampil_satu(b)
            ketemu = True
    if ketemu == False:
        print("Barang tidak ditemukan.")

def urut():
    pil = input("Urutkan berdasarkan 1. Harga 2. Stok: ")
    arah = input("Pilih arah 1. Menaik 2. Menurun: ")
    if pil == "1":
        key = "harga"
    elif pil == "2":
        key = "stok"
    else:
        print("Pilihan tidak valid.")
        return
    if arah != "1" and arah != "2":
        print("Pilihan tidak valid.")
        return

    # di-copy biar urutan data asli gak berubah
    data = barang.copy()
    for i in range(len(data)):
        for j in range(len(data) - i - 1):
            kiri = data[j][key]
            kanan = data[j + 1][key]
            if (arah == "1" and kiri > kanan) or (arah == "2" and kiri < kanan):
                tmp = data[j]
                data[j] = data[j + 1]
                data[j + 1] = tmp

    judul()
    for b in data:
        tampil_satu(b)

# transaksi & validasi (orang 2)

def angka(tanya):
    while True:
        try:
            n = int(input(tanya))
            if n >= 0:
                return n
            print("Jumlah tidak boleh kurang dari nol.")
        except ValueError:
            print("Masukkan angka yang valid.")

def status(stok):
    if stok == 0:
        return "HABIS"
    elif stok <= 5:
        return "MENIPIS"
    else:
        return "Tersedia"

def masuk():
    i = cari(input("Masukkan kode barang: ").upper())
    if i == -1:
        print("Barang tidak ditemukan.")
        return
    jml = angka("Masukkan jumlah barang yang masuk: ")
    if jml > 0:
        barang[i]["stok"] += jml
        simpan()
        catat("MASUK", barang[i], jml)
        print("Stok barang berhasil ditambahkan.")

def jual():
    i = cari(input("Masukkan kode barang: ").upper())
    if i == -1:
        print("Barang tidak ditemukan.")
        return
    b = barang[i]
    judul()
    tampil_satu(b)
    jml = angka("Masukkan jumlah barang yang dibeli: ")
    if jml == 0:
        print("Transaksi dibatalkan.")
    elif jml > b["stok"]:
        print("Stok barang tidak mencukupi.")
    else:
        b["stok"] -= jml
        simpan()
        catat("KELUAR", b, jml)
        print("Total pembayaran: Rp", jml * b["harga"])
        if b["stok"] <= 5:
            print("Peringatan: stok barang yang tersisa:", b["stok"])

# CRUD barang (orang 1)

def judul():
    print("-" * 63)
    print("Kode".ljust(8), "Nama Barang".ljust(25), "Harga".ljust(12), "Stok".ljust(6), "Status")
    print("-" * 63)

def tampil_satu(b):
    harga = "Rp " + str(b["harga"])
    print(b["kode"].ljust(8), b["nama"][:25].ljust(25), harga.ljust(12), str(b["stok"]).ljust(6), status(b["stok"]))

def tampil():
    if len(barang) == 0:
        print("Data barang belum tersedia.")
        return
    judul()
    for b in barang:
        tampil_satu(b)

def tambah():
    kode = input("Masukkan kode barang: ").upper()
    nama = input("Masukkan nama barang: ")
    # tanda ; gak boleh karena dipakai pemisah di file
    if kode == "" or nama == "" or ";" in kode or ";" in nama:
        print("Kode dan nama barang tidak valid.")
        return
    if cari(kode) != -1:
        print("Kode barang sudah terdaftar.")
        return
    hrg = angka("Masukkan harga barang: ")
    if hrg == 0:
        print("Harga barang tidak boleh nol.")
        return
    stk = angka("Masukkan stok barang: ")

    barang.append({"kode": kode, "nama": nama, "harga": hrg, "stok": stk})
    simpan()
    if stk > 0:
        catat("MASUK", barang[-1], stk)
    print("Barang berhasil ditambahkan.")

def ubah():
    i = cari(input("Masukkan kode barang: ").upper())
    if i == -1:
        print("Barang tidak ditemukan.")
        return
    nama = input("Masukkan nama baru (tekan Enter untuk mempertahankan): ")
    hrg = angka("Masukkan harga baru (isi 0 untuk mempertahankan): ")
    if ";" in nama:
        print("Nama barang tidak boleh menggunakan tanda titik koma (;).")
        return
    if nama != "":
        barang[i]["nama"] = nama
    if hrg > 0:
        barang[i]["harga"] = hrg
    simpan()
    print("Data barang berhasil diperbarui.")

def hapus():
    i = cari(input("Masukkan kode barang: ").upper())
    if i == -1:
        print("Barang tidak ditemukan.")
        return
    yakin = input("Apakah Anda yakin ingin menghapus " + barang[i]["nama"] + "? (y/n): ")
    if yakin == "y":
        barang.pop(i)
        simpan()
        print("Barang berhasil dihapus.")

# menu

def menu_admin():
    while True:
        bersihkan_layar(enter=False)
        print("\n ADMIN ")
        print("1. Lihat barang \n2. Tambah barang \n3. Ubah barang \n4. Hapus barang \n5. Catat barang masuk \n6. Cari barang \n7. Urutkan barang \n8. Lihat laporan \n0. Logout")
        pil = input("Pilih menu: ")
        if pil == "1":
            tampil()
        elif pil == "2":
            tambah()
        elif pil == "3":
            ubah()
        elif pil == "4":
            hapus()
        elif pil == "5":
            masuk()
        elif pil == "6":
            cari_barang()
        elif pil == "7":
            urut()
        elif pil == "8":
            laporan()
        elif pil == "0":
            break
        else:
            print("Menu tidak tersedia.")
        bersihkan_layar()

def menu_kasir():
    while True:
        bersihkan_layar(enter=False)
        print("\n KASIR ")
        print("1. Lihat barang \n2. Cari barang \n3. Urutkan barang \n4. Catat penjualan \n0. Logout")
        pil = input("Pilih menu: ")
        if pil == "1":
            tampil()
        elif pil == "2":
            cari_barang()
        elif pil == "3":
            urut()
        elif pil == "4":
            jual()
        elif pil == "0":
            break
        else:
            print("Menu tidak tersedia.")
        bersihkan_layar()

def main():
    try:
        muat()
    except (ValueError, IndexError):
        # distop biar file yang rusak gak ketimpa
        print("File data rusak, cek barang.txt / riwayat.txt")
        return

    salah = 0
    while salah < 3:
        bersihkan_layar(enter=False)
        print("\n LOGIN  (kosongkan username buat keluar)")
        user = input("Username: ")
        if user == "":
            break
        pw = input("Password: ")
        if user == "admin" and pw == "admin123":
            salah = 0
            menu_admin()
        elif user == "kasir" and pw == "kasir123":
            salah = 0
            menu_kasir()
        else:
            salah += 1
            print("Login gagal")
            bersihkan_layar()
    print("Program selesai")

main()