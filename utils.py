"""Fungsi bantu: tanggal, format rupiah, input angka, dan tampilan data obat."""
import math
from datetime import datetime

from config import BATAS_HARI_KEDALUWARSA, FORMAT_TANGGAL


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
