from colored import Fore, Style
from auth import login, register_user
from menu_admin import jalankan_menu_admin
from menu_user import jalankan_menu_user
from utils import ask_select, clear_screen, ensure_data_files, pause, teks_warna

def main() -> None:
    ensure_data_files()

    while True:
        clear_screen()
        print(teks_warna("==========================================", f"{Fore.yellow}{Style.bold}"))
        print(teks_warna("     SELAMAT DATANG DI WAFFLELICIOUS      ", f"{Fore.yellow}{Style.bold}"))
        print(teks_warna("==========================================", f"{Fore.yellow}{Style.bold}"))

        pilihan = ask_select(
            "Menu Utama:",
            [
                ("Login (Admin / User)", "login"),
                ("Daftar Akun User Baru", "register"),
                ("Keluar Program", "exit"),
            ],
        )

        if pilihan is None or pilihan == "exit":
            print(teks_warna("\nTerima kasih telah mengunjungi WAFFLELICIOUS. Sampai jumpa!", Fore.yellow))
            break

        if pilihan == "login":
            user = login()
            if user:
                pause("\nTekan Enter untuk masuk ke dashboard...")
                jalankan_menu_admin(user) if user["role"] == "admin" else jalankan_menu_user(user)
            else:
                pause()
        elif pilihan == "register":
            register_user()
            pause()

if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print(teks_warna("\n\nProgram dihentikan oleh pengguna.", Fore.red))