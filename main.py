"""Program utama: menu dan alur aplikasi. Jalankan file ini."""
from fitur_crud import cari_obat, hapus_obat, tambah_obat, tampilkan_obat, update_stok
from fitur_peringatan import cek_kedaluwarsa, cek_stok, laporan
from penyimpanan import muat_data, simpan_data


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
