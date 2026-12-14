"""Fitur pengelolaan data: tambah, tampil, cari, update stok, dan hapus."""
from datetime import datetime

from config import FORMAT_TANGGAL
from penyimpanan import simpan_data
from utils import baca_angka, cetak_obat, parse_tanggal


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
