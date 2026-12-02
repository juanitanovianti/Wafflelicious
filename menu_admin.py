from crud_menu import (
    cari_menu,
    hapus_menu,
    ringkasan_menu_dan_stok,
    tambah_menu,
    tampilkan_menu,
    ubah_menu,
    urutkan_menu,
)
from crud_transaksi import (
    cari_struk_berdasarkan_nama,
    hapus_transaksi_admin,
    laporan_ringkasan_transaksi,
    tampilkan_daftar_struk,
    urutkan_transaksi,
)
from utils import ask_select, cetak_header, cetak_sukses, clear_screen, pause

def sub_menu_waffle() -> None:

    aksi_menu = {
        "lihat": tampilkan_menu,
        "tambah": tambah_menu,
        "ubah": ubah_menu,
        "hapus": hapus_menu,
        "cari": cari_menu,
        "urutkan": urutkan_menu,
        "ringkasan": ringkasan_menu_dan_stok,
    }

    while True:
        clear_screen()
        cetak_header("KELOLA MENU WAFFLE (WAFFLELICIOUS)")
        pilihan = ask_select(
            "Pilih operasi menu waffle:",
            [
                ("Lihat Semua Menu Waffle", "lihat"),
                ("Tambah Menu Waffle", "tambah"),
                ("Ubah Menu / Harga / Stok", "ubah"),
                ("Hapus Menu Waffle", "hapus"),
                ("Cari Menu Waffle", "cari"),
                ("Urutkan Menu Waffle", "urutkan"),
                ("Ringkasan Katalog & Stok", "ringkasan"),
                ("Kembali ke Panel Admin", "kembali"),
            ],
        )

        if pilihan is None or pilihan == "kembali":
            break

        clear_screen()
        aksi_menu[pilihan]()
        pause()

def sub_menu_struk_transaksi(user: dict) -> None:
    aksi_trx = {
        "lihat": tampilkan_daftar_struk,
        "cari_nama": cari_struk_berdasarkan_nama,
        "urutkan": urutkan_transaksi,
        "hapus": hapus_transaksi_admin,
        "laporan": laporan_ringkasan_transaksi,
    }

    while True:
        clear_screen()
        cetak_header("KELOLA STRUK & TRANSAKSI (WAFFLELICIOUS)")
        pilihan = ask_select(
            "Pilih operasi struk/transaksi:",
            [
                ("Lihat Semua Struk Transaksi", "lihat"),
                ("Cari Struk berdasarkan Nama", "cari_nama"),
                ("Urutkan Struk Transaksi", "urutkan"),
                ("Hapus Struk Transaksi", "hapus"),
                ("Laporan & Ringkasan Transaksi", "laporan"),
                ("Kembali ke Panel Admin", "kembali"),
            ],
        )

        if pilihan is None or pilihan == "kembali":
            break

        clear_screen()
        aksi_trx[pilihan]()
        pause()

def jalankan_menu_admin(user: dict) -> None:
    while True:
        clear_screen()
        cetak_header(f"PANEL ADMIN WAFFLELICIOUS | {user['nama']}")
        pilihan = ask_select(
            "Pilih kategori pengelolaan:",
            [
                ("Kelola Menu Waffle (CRUD Menu)", "menu_waffle"),
                ("Kelola Struk & Transaksi (CRUD Struk)", "struk_transaksi"),
                ("Logout", "logout"),
            ],
        )

        if pilihan is None or pilihan == "logout":
            cetak_sukses("Berhasil logout dari akun admin")
            pause()
            break

        if pilihan == "menu_waffle":
            sub_menu_waffle()
        elif pilihan == "struk_transaksi":
            sub_menu_struk_transaksi(user)