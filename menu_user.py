from crud_menu import tampilkan_menu
from crud_transaksi import buat_pesanan
from utils import ask_select, cetak_header, cetak_sukses, clear_screen, pause

def jalankan_menu_user(user: dict) -> None:
    aksi = {
        "lihat_menu": tampilkan_menu,
        "pesan": lambda: buat_pesanan(user),
    }

    while True:
        clear_screen()
        cetak_header(f"MENU PELANGGAN WAFFLELICIOUS | {user['nama']}")
        pilihan = ask_select(
            "Silakan pilih layanan:",
            [
                ("Lihat Menu Waffle", "lihat_menu"),
                ("Pesan & Beli Waffle", "pesan"),
                ("Logout", "logout"),
            ],
        )

        if pilihan is None or pilihan == "logout":
            cetak_sukses("Berhasil logout dari akun user")
            pause()
            break

        clear_screen()
        aksi[pilihan]()
        pause()