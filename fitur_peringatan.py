"""Fitur peringatan stok menipis, kedaluwarsa, dan laporan ringkasan."""
from config import BATAS_HARI_KEDALUWARSA, BATAS_STOK_MINIMAL
from utils import format_rupiah, hitung_sisa_hari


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
