import json
import os
from datetime import datetime
import inquirer
from colored import Fore, Style
from prettytable import PrettyTable

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, "data")

USERS_FILE = os.path.join(DATA_DIR, "users.json")
MENU_FILE = os.path.join(DATA_DIR, "menu_waffle.json")
TRANSAKSI_FILE = os.path.join(DATA_DIR, "transaksi.json")

KATEGORI_WAFFLE: tuple[str, ...] = ("Original", "Sweet", "Savory")
ATURAN_DISKON: tuple[tuple[int, int], ...] = ((75000, 10), (50000, 5))

DEFAULT_DATA: dict[str, list[dict]] = {
    USERS_FILE: [
        {"username": "admin", "password": "123", "nama": "Admin Wafflelicious", "role": "admin"},
    ],
    MENU_FILE: [
        {"kode": "WF01", "nama": "Classic Crispy Waffle", "kategori": "Original", "harga": 15000, "stok": 25, "terjual": 10},
        {"kode": "WF02", "nama": "Belgian Choco Hazelnut", "kategori": "Sweet", "harga": 22000, "stok": 18, "terjual": 14},
        {"kode": "WF03", "nama": "Matcha White Choco", "kategori": "Sweet", "harga": 24000, "stok": 12, "terjual": 7},
        {"kode": "WF04", "nama": "Smoky Beef & Cheese", "kategori": "Savory", "harga": 26000, "stok": 10, "terjual": 5},
    ],
    TRANSAKSI_FILE: [
        {
            "no_struk": "TRX-20261201-0001",
            "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "username": "budi",
            "nama_pelanggan": "Budi Santoso",
            "items": [
                {"kode": "WF01", "nama": "Classic Crispy Waffle", "harga": 15000, "jumlah": 2, "subtotal": 30000}
            ],
            "subtotal_kotor": 30000,
            "diskon": 0,
            "total_bayar": 30000,
            "uang_bayar": 50000,
            "kembalian": 20000,
        }
    ],
}

def teks_warna(teks: str, warna: str) -> str:
    return f"{warna}{teks}{Style.reset}"

def cetak_header(judul: str) -> None:
    garis = "=" * 46
    print(teks_warna(f"\n{garis}", Fore.yellow))
    print(teks_warna(judul.upper().center(46), f"{Fore.yellow}{Style.bold}"))
    print(teks_warna(garis, Fore.yellow))

def cetak_sukses(pesan: str) -> None:
    print(teks_warna(f"\n[OK] {pesan}", Fore.green))

def cetak_error(pesan: str) -> None:
    print(teks_warna(f"[!] {pesan}", Fore.red))

def cetak_info(pesan: str) -> None:
    print(teks_warna(f"[i] {pesan}", Fore.cyan))

def clear_screen() -> None:
    os.system("cls" if os.name == "nt" else "clear")

def pause(msg: str = "\nTekan Enter untuk melanjutkan...") -> None:
    try:
        input(teks_warna(msg, Fore.light_gray))
    except (EOFError, KeyboardInterrupt):
        print()

def load_json(filepath: str) -> list[dict]:
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (FileNotFoundError, json.JSONDecodeError, OSError):
        return []

def save_json(filepath: str, data: list[dict]) -> bool:
    try:
        os.makedirs(os.path.dirname(filepath), exist_ok=True)
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except OSError as err:
        cetak_error(f"Gagal menyimpan data: {err}")
        return False

def ensure_data_files() -> None:
    os.makedirs(DATA_DIR, exist_ok=True)
    for filepath, initial_data in DEFAULT_DATA.items():
        if not os.path.exists(filepath):
            save_json(filepath, initial_data)

def format_rupiah(nominal: int | float) -> str:
    return "Rp " + f"{int(nominal):,}".replace(",", ".")

def normalisasi_teks(teks: str) -> str:
    return " ".join(teks.strip().split()).title()

def cari_by_field(data: list[dict], field: str, keyword: str) -> list[dict]:
    kunci = keyword.strip().lower()
    return [row for row in data if kunci in str(row.get(field, "")).strip().lower()]

def urutkan_data(data: list[dict], atribut: str, descending: bool = False) -> list[dict]:
    """Sorting generik untuk atribut teks maupun numerik."""
    return sorted(
        data,
        key=lambda x: str(x[atribut]).strip().lower() if isinstance(x[atribut], str) else x[atribut],
        reverse=descending,
    )

def tampilkan_tabel(headers: list[str], rows: list[list]) -> None:
    colored_headers = [teks_warna(h, f"{Fore.cyan}{Style.bold}") for h in headers]
    table = PrettyTable(colored_headers)
    table.align = "l"
    table.add_rows(rows)
    print(table)

def ask_select(message: str, choices: list[tuple[str, str]]) -> str | None:
    try:
        ans = inquirer.prompt(
            [inquirer.List("pilihan", message=teks_warna(message, Fore.light_yellow), choices=choices, carousel=True)]
        )
        return str(ans["pilihan"]) if ans else None
    except (EOFError, KeyboardInterrupt):
        return None

def input_teks(prompt_text: str, allow_empty: bool = False) -> str | None:
    while True:
        try:
            val = input(teks_warna(prompt_text, Fore.white)).strip()
            if not val and not allow_empty:
                cetak_error("Input tidak boleh kosong.")
                continue
            return val
        except (EOFError, KeyboardInterrupt):
            print()
            cetak_info("Input dibatalkan.")
            return None

def input_int(prompt_text: str, min_val: int = 0, allow_zero: bool = True) -> int | None:
    while True:
        try:
            raw = input(teks_warna(prompt_text, Fore.white)).strip()
            angka = int(raw)
            if angka < min_val or (not allow_zero and angka == 0):
                cetak_error(f"Nilai minimal adalah {max(min_val, 1 if not allow_zero else min_val)}.")
                continue
            return angka
        except ValueError:
            cetak_error("Input harus berupa bilangan bulat.")
        except (EOFError, KeyboardInterrupt):
            print()
            cetak_info("Input dibatalkan.")
            return None