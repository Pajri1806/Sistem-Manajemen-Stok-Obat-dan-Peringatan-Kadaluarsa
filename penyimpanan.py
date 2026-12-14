"""Membaca, memvalidasi, dan menyimpan data obat ke file JSON."""
import json
import os

from config import NAMA_FILE
from utils import parse_tanggal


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


def muat_data() -> dict:
    if not os.path.exists(NAMA_FILE):
        print(f"Info: File data belum ditemukan di:\n  {NAMA_FILE}")
        print("Program dimulai dengan data kosong (file baru akan dibuat saat menyimpan).")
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
