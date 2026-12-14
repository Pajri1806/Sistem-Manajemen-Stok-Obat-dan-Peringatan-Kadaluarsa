import json
import math
import os
from datetime import datetime

NAMA_FILE = "data_obat.json"
BATAS_STOK_MINIMAL = 10
BATAS_HARI_KEDALUWARSA = 30
FORMAT_TANGGAL = "%d-%m-%Y"

def parse_tanggal(tanggal_str: str):
    """Mengubah string DD-MM-YYYY menjadi objek date, atau None jika tidak valid."""
    try:
        return datetime.strptime(tanggal_str.strip(), FORMAT_TANGGAL).date()
    except (ValueError, AttributeError):
        return None


def hitung_sisa_hari(tanggal_str: str) -> int:
    tanggal_exp = datetime.strptime(tanggal_str, FORMAT_TANGGAL).date()
    return (tanggal_exp - datetime.now().date()).days


def format_rupiah(nominal: float) -> str:
    return f"Rp {nominal:,.0f}".replace(",", ".")


def baca_angka(prompt: str, tipe):
    """Membaca angka non-negatif (int/float). Mengembalikan None jika tidak valid."""
    try:
        nilai = tipe(input(prompt).strip())
    except ValueError:
        print("Input harus berupa angka yang valid!")
        return None
    if tipe is float and not math.isfinite(nilai):
        print("Angka tidak valid!")
        return None
    if nilai < 0:
        print("Nilai tidak boleh negatif!")
        return None
    return nilai


def obat_valid(obat) -> bool:
    """Memeriksa struktur satu entri obat dari file."""
    if not isinstance(obat, dict):
        return False
    try:
        return (
            isinstance(obat["nama"], str)
            and isinstance(obat["stok"], int)
            and not isinstance(obat["stok"], bool)
            and obat["stok"] >= 0
            and isinstance(obat["harga"], (int, float))
            and not isinstance(obat["harga"], bool)
            and obat["harga"] >= 0
            and parse_tanggal(obat["kedaluwarsa"]) is not None
        )
    except KeyError:
        return False


def cetak_obat(kode: str, obat: dict, tampilkan_status: bool = False) -> None:
    print("-" * 36)
    print(f"Kode Obat : {kode}")
    print(f"Nama Obat : {obat['nama']}")
    print(f"Stok      : {obat['stok']}")
    print(f"Harga     : {format_rupiah(obat['harga'])}")

    if not tampilkan_status:
        print(f"Expired   : {obat['kedaluwarsa']}")
        return

    sisa_hari = hitung_sisa_hari(obat["kedaluwarsa"])
    if sisa_hari < 0:
        status_exp = "KEDALUWARSA"
    elif sisa_hari <= BATAS_HARI_KEDALUWARSA:
        status_exp = f"H-{sisa_hari} hari"
    else:
        status_exp = "Aman"
    print(f"Expired   : {obat['kedaluwarsa']} ({status_exp})")

def muat_data() -> dict:
    if not os.path.exists(NAMA_FILE):
        return {}
    try:
        with open(NAMA_FILE, "r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        print("Peringatan: Gagal membaca file data, memulai dengan data kosong.")
        return {}

    if not isinstance(data, dict):
        return {}

    bersih = {}
    for kode, obat in data.items():
        if obat_valid(obat):
            bersih[kode] = obat
        else:
            print(f"Peringatan: Data '{kode}' rusak/tidak valid dan dilewati.")
    return bersih


def simpan_data(data_obat: dict) -> None:
    """Menyimpan secara atomik: tulis ke file sementara lalu timpa file asli."""
    sementara = NAMA_FILE + ".tmp"
    try:
        with open(sementara, "w", encoding="utf-8") as file:
            json.dump(data_obat, file, indent=4, ensure_ascii=False)
        os.replace(sementara, NAMA_FILE)
    except OSError as e:
        print(f"Gagal menyimpan data ke file: {e}")

def tambah_obat(data_obat: dict) -> None:
    print("\n=== TAMBAH DATA OBAT ===")

    kode = input("Masukkan kode obat: ").strip().upper()
    if not kode:
        print("Kode obat tidak boleh kosong!")
        return
    if kode in data_obat:
        print("Kode obat sudah terdaftar!")
        return

    nama = input("Masukkan nama obat: ").strip()
    if not nama:
        print("Nama obat tidak boleh kosong!")
        return

    stok = baca_angka("Masukkan jumlah stok: ", int)
    if stok is None:
        return
    harga = baca_angka("Masukkan harga obat (Rp): ", float)
    if harga is None:
        return

    tanggal = parse_tanggal(input(f"Tanggal kedaluwarsa ({FORMAT_TANGGAL}): "))
    if tanggal is None:
        print("Format tanggal tidak valid! Gunakan DD-MM-YYYY, contoh: 31-12-2026.")
        return

    if tanggal < datetime.now().date():
        konfirmasi = input("Tanggal tersebut sudah lewat. Tetap simpan? (y/n): ").strip().lower()
        if konfirmasi != "y":
            print("Penambahan data dibatalkan.")
            return

    data_obat[kode] = {
        "nama": nama,
        "stok": stok,
        "harga": harga,
        # Disimpan dalam format baku (mis. "1-2-2027" menjadi "01-02-2027")
        "kedaluwarsa": tanggal.strftime(FORMAT_TANGGAL),
    }
    simpan_data(data_obat)
    print("Data obat berhasil ditambahkan dan disimpan!")


def tampilkan_obat(data_obat: dict) -> None:
    print("\n=== DAFTAR STOK OBAT ===")

    if not data_obat:
        print("Belum ada data obat.")
        return

    for kode, obat in data_obat.items():
        cetak_obat(kode, obat, tampilkan_status=True)


def cari_obat(data_obat: dict) -> None:
    print("\n=== CARI DATA OBAT ===")

    keyword = input("Masukkan nama atau kode obat: ").strip().lower()
    if not keyword:
        print("Kata kunci pencarian tidak boleh kosong!")
        return

    hasil = [
        (kode, obat)
        for kode, obat in data_obat.items()
        if keyword in obat["nama"].lower() or keyword in kode.lower()
    ]

    if not hasil:
        print("Obat tidak ditemukan!")
        return

    for kode, obat in hasil:
        cetak_obat(kode, obat)


def update_stok(data_obat: dict) -> None:
    print("\n=== UPDATE STOK OBAT ===")

    kode = input("Masukkan kode obat: ").strip().upper()
    if kode not in data_obat:
        print("Kode obat tidak ditemukan!")
        return

    print(f"Stok saat ini untuk {data_obat[kode]['nama']}: {data_obat[kode]['stok']}")
    stok_baru = baca_angka("Masukkan jumlah stok baru: ", int)
    if stok_baru is None:
        return

    data_obat[kode]["stok"] = stok_baru
    simpan_data(data_obat)
    print("Stok berhasil diperbarui!")


def hapus_obat(data_obat: dict) -> None:
    print("\n=== HAPUS DATA OBAT ===")

    kode = input("Masukkan kode obat: ").strip().upper()
    if kode not in data_obat:
        print("Kode obat tidak ditemukan!")
        return

    nama_obat = data_obat[kode]["nama"]
    konfirmasi = input(f"Yakin ingin menghapus '{nama_obat}' ({kode})? (y/n): ").strip().lower()
    if konfirmasi == "y":
        del data_obat[kode]
        simpan_data(data_obat)
        print("Data obat berhasil dihapus!")
    else:
        print("Penghapusan dibatalkan.")


def cek_stok(data_obat: dict) -> None:
    print("\n=== PERINGATAN STOK OBAT ===")

    ditemukan = False
    for kode, obat in data_obat.items():
        if obat["stok"] <= BATAS_STOK_MINIMAL:
            print("-" * 36)
            print("PERINGATAN! Stok obat menipis")
            print(f"Kode Obat : {kode}")
            print(f"Nama Obat : {obat['nama']}")
            print(f"Sisa Stok : {obat['stok']}")
            ditemukan = True

    if not ditemukan:
        print(f"Semua stok obat masih di atas batas minimal ({BATAS_STOK_MINIMAL}).")


def cek_kedaluwarsa(data_obat: dict) -> None:
    print("\n=== PERINGATAN KEDALUWARSA ===")

    ditemukan = False
    for kode, obat in data_obat.items():
        selisih = hitung_sisa_hari(obat["kedaluwarsa"])

        if selisih < 0:
            print("-" * 36)
            print("OBAT SUDAH KEDALUWARSA!")
            print(f"Kode Obat : {kode}")
            print(f"Nama Obat : {obat['nama']}")
            print(f"Tanggal   : {obat['kedaluwarsa']} (lewat {abs(selisih)} hari)")
            ditemukan = True

        elif selisih <= BATAS_HARI_KEDALUWARSA:
            print("-" * 36)
            print("PERINGATAN! Obat mendekati kedaluwarsa")
            print(f"Kode Obat : {kode}")
            print(f"Nama Obat : {obat['nama']}")
            print(f"Sisa Hari : {selisih} hari ({obat['kedaluwarsa']})")
            ditemukan = True

    if not ditemukan:
        print(f"Tidak ada obat yang kedaluwarsa atau <= {BATAS_HARI_KEDALUWARSA} hari lagi.")


def laporan(data_obat: dict) -> None:
    print("\n=== LAPORAN STOK OBAT ===")

    total_jenis = len(data_obat)
    total_stok = sum(obat["stok"] for obat in data_obat.values())
    total_nilai = sum(obat["stok"] * obat["harga"] for obat in data_obat.values())
    jumlah_menipis = sum(1 for obat in data_obat.values() if obat["stok"] <= BATAS_STOK_MINIMAL)
    jumlah_exp = sum(1 for obat in data_obat.values() if hitung_sisa_hari(obat["kedaluwarsa"]) < 0)

    print(f"Total Jenis Obat      : {total_jenis}")
    print(f"Total Unit Stok       : {total_stok}")
    print(f"Estimasi Nilai Stok   : {format_rupiah(total_nilai)}")
    print(f"Obat Stok Menipis     : {jumlah_menipis}")
    print(f"Obat Kedaluwarsa      : {jumlah_exp}")

def menu_utama() -> None:
    data_obat = muat_data()

    daftar_menu = {
        "1": ("Tambah Data Obat", tambah_obat),
        "2": ("Tampilkan Data Obat", tampilkan_obat),
        "3": ("Cari Data Obat", cari_obat),
        "4": ("Update Stok Obat", update_stok),
        "5": ("Hapus Data Obat", hapus_obat),
        "6": ("Cek Stok Menipis", cek_stok),
        "7": ("Cek Kedaluwarsa", cek_kedaluwarsa),
        "8": ("Laporan Stok Obat", laporan),
    }

    try:
        while True:
            print("\n" + "=" * 36)
            print(" SISTEM MANAJEMEN STOK OBAT")
            print(" DAN PERINGATAN KEDALUWARSA")
            print("=" * 36)
            for key, (label, _) in daftar_menu.items():
                print(f"{key}. {label}")
            print("9. Keluar")
            print("=" * 36)

            pilihan = input("Pilih menu (1-9): ").strip()

            if pilihan == "9":
                break
            elif pilihan in daftar_menu:
                _, fungsi = daftar_menu[pilihan]
                fungsi(data_obat)
            else:
                print("Pilihan tidak valid! Silakan pilih 1-9.")
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")
    finally:
        simpan_data(data_obat)

    print("Terima kasih telah menggunakan program!")


if __name__ == "__main__":
    menu_utama()
