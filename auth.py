from colored import Fore
from utils import (
    USERS_FILE,
    cetak_error,
    cetak_header,
    cetak_sukses,
    input_teks,
    load_json,
    normalisasi_teks,
    save_json,
    teks_warna,
)

def cari_user(username: str, users: list[dict]) -> dict | None:
    kunci = username.strip().lower()
    return next((u for u in users if str(u["username"]).strip().lower() == kunci), None)

def login() -> dict | None:
    users = load_json(USERS_FILE)
    cetak_header("LOGIN WAFFLELICIOUS")
    username = input_teks("Username: ")
    if username is None:
        return None
    password = input_teks("Password: ")
    if password is None:
        return None

    user = cari_user(username, users)
    if user and user["password"] == password:
        cetak_sukses(f"Selamat datang, {user['nama']} ({teks_warna(user['role'].upper(), Fore.yellow)})!")
        return user

    print()
    cetak_error("Username atau password salah.")
    return None


def register_user() -> bool:
    users = load_json(USERS_FILE)
    cetak_header("REGISTRASI PELANGGAN WAFFLELICIOUS")
    nama_raw = input_teks("Nama Lengkap: ")
    if nama_raw is None:
        return False

    while True:
        uname_raw = input_teks("Username baru: ")
        if uname_raw is None:
            return False
        username = uname_raw.strip().lower().replace(" ", "_")
        if cari_user(username, users):
            cetak_error("Username sudah digunakan.")
            continue
        break

    password = input_teks("Password: ")
    if password is None:
        return False

    users.append({"username": username, "password": password, "nama": normalisasi_teks(nama_raw), "role": "user"})
    if save_json(USERS_FILE, users):
        cetak_sukses(f"Akun '{username}' berhasil dibuat. Silakan login.")
        return True
    return False