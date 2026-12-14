"""Konfigurasi dan konstanta program."""
import os

# File data dicari di folder yang sama dengan file ini
NAMA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_obat.json")
BATAS_STOK_MINIMAL = 10
BATAS_HARI_KEDALUWARSA = 30
FORMAT_TANGGAL = "%d-%m-%Y"
