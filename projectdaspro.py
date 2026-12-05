from datetime import datetime

data_obat = {}

def tambah_obat():
    print("\n=== TAMBAH DATA OBAT ===")

    kode = input("Masukkan kode obat: ").upper()

    if kode in data_obat:
        print("Kode obat sudah terdaftar!")
        return

    nama = input("Masukkan nama obat: ")

    try:
        stok = int(input("Masukkan jumlah stok: "))
        harga = float(input("Masukkan harga obat: "))
        tanggal = input("Tanggal kedaluwarsa (DD-MM-YYYY): ")

        datetime.strptime(tanggal, "%d-%m-%Y")

        if stok < 0 or harga < 0:
            print("Stok dan harga tidak boleh negatif!")
            return

        data_obat[kode] = {
            "nama": nama,
            "stok": stok,
            "harga": harga,
            "kedaluwarsa": tanggal
        }

        print("Data obat berhasil ditambahkan!")

    except ValueError:
        print("Input tidak valid! Periksa angka dan format tanggal.")

def tampilkan_obat():
    print("\n=== DAFTAR STOK OBAT ===")

    if not data_obat:
        print("Belum ada data obat.")
        return

    for kode, obat in data_obat.items():
        print("--------------------------------")
        print("Kode Obat :", kode)
        print("Nama Obat :", obat["nama"])
        print("Stok      :", obat["stok"])
        print("Harga     : Rp", obat["harga"])
        print("Expired   :", obat["kedaluwarsa"])

def cari_obat():
    print("\n=== CARI DATA OBAT ===")

    nama = input("Masukkan nama obat: ").lower()
    ditemukan = False

    for kode, obat in data_obat.items():
        if nama in obat["nama"].lower():
            print("Kode Obat :", kode)
            print("Nama Obat :", obat["nama"])
            print("Stok      :", obat["stok"])
            print("Expired   :", obat["kedaluwarsa"])
            ditemukan = True

    if not ditemukan:
        print("Obat tidak ditemukan!")

def update_stok():
    print("\n=== UPDATE STOK OBAT ===")

    kode = input("Masukkan kode obat: ").upper()

    if kode in data_obat:
        try:
            stok_baru = int(input("Masukkan jumlah stok baru: "))

            if stok_baru < 0:
                print("Stok tidak boleh negatif!")
            else:
                data_obat[kode]["stok"] = stok_baru
                print("Stok berhasil diperbarui!")

        except ValueError:
            print("Masukkan angka yang benar!")

    else:
        print("Kode obat tidak ditemukan!")

def hapus_obat():
    print("\n=== HAPUS DATA OBAT ===")

    kode = input("Masukkan kode obat: ").upper()

    if kode in data_obat:
        del data_obat[kode]
        print("Data obat berhasil dihapus!")
    else:
        print("Kode obat tidak ditemukan!")

def cek_stok():
    print("\n=== PERINGATAN STOK OBAT ===")

    ditemukan = False

    for kode, obat in data_obat.items():
        if obat["stok"] <= 10:
            print("PERINGATAN! Stok obat menipis")
            print("Nama Obat :", obat["nama"])
            print("Sisa Stok :", obat["stok"])
            ditemukan = True

    if not ditemukan:
        print("Semua stok obat masih mencukupi.")

def cek_kedaluwarsa():
    print("\n=== PERINGATAN KEDALUWARSA ===")

    hari_ini = datetime.now().date()
    ditemukan = False

    for kode, obat in data_obat.items():

        tanggal_exp = datetime.strptime(
            obat["kedaluwarsa"], "%d-%m-%Y"
        ).date()

        selisih = (tanggal_exp - hari_ini).days

        if selisih < 0:
            print("OBAT SUDAH KEDALUWARSA!")
            print("Nama Obat :", obat["nama"])
            print("Tanggal   :", obat["kedaluwarsa"])
            ditemukan = True

        elif selisih <= 30:
            print("PERINGATAN! Obat mendekati kedaluwarsa")
            print("Nama Obat :", obat["nama"])
            print("Sisa Hari :", selisih)
            ditemukan = True

    if not ditemukan:
        print("Tidak ada obat yang mendekati kedaluwarsa.")

def laporan():
    print("\n=== LAPORAN STOK OBAT ===")

    total_jenis = len(data_obat)
    total_stok = 0

    for obat in data_obat.values():
        total_stok += obat["stok"]

    print("Total Jenis Obat :", total_jenis)
    print("Total Stok Obat  :", total_stok)

def menu_utama():

    while True:

        print("\n====================================")
        print(" SISTEM MANAJEMEN STOK OBAT")
        print(" DAN PERINGATAN KEDALUWARSA")
        print("====================================")
        print("1. Tambah Data Obat")
        print("2. Tampilkan Data Obat")
        print("3. Cari Data Obat")
        print("4. Update Stok Obat")
        print("5. Hapus Data Obat")
        print("6. Cek Stok Menipis")
        print("7. Cek Kedaluwarsa")
        print("8. Laporan Stok Obat")
        print("9. Keluar")
        print("====================================")

        pilihan = input("Pilih menu (1-9): ")

        if pilihan == "1":
            tambah_obat()

        elif pilihan == "2":
            tampilkan_obat()

        elif pilihan == "3":
            cari_obat()

        elif pilihan == "4":
            update_stok()

        elif pilihan == "5":
            hapus_obat()

        elif pilihan == "6":
            cek_stok()

        elif pilihan == "7":
            cek_kedaluwarsa()

        elif pilihan == "8":
            laporan()

        elif pilihan == "9":
            print("Terima kasih telah menggunakan program!")
            break

        else:
            print("Pilihan tidak valid! Silakan pilih 1-9.")

menu_utama()
