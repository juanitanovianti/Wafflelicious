from colored import Fore
from utils import (
    KATEGORI_WAFFLE,
    MENU_FILE,
    ask_select,
    cari_by_field,
    cetak_error,
    cetak_header,
    cetak_info,
    cetak_sukses,
    format_rupiah,
    input_int,
    input_teks,
    load_json,
    normalisasi_teks,
    save_json,
    tampilkan_tabel,
    teks_warna,
    urutkan_data,
)

def tampilkan_menu(data_menu: list[dict] | None = None, judul: str = "DAFTAR MENU WAFFLELICIOUS") -> None:
    daftar = load_json(MENU_FILE) if data_menu is None else data_menu
    cetak_header(judul)
    if not daftar:
        cetak_info("Belum ada data menu waffle.")
        return

    kategori_unik: set[str] = {str(m["kategori"]).strip() for m in daftar}
    print(teks_warna(f"Kategori tersedia: {', '.join(sorted(kategori_unik))}", Fore.magenta))

    rows = [
        [
            teks_warna(m["kode"].upper(), Fore.yellow),
            m["nama"],
            m["kategori"],
            teks_warna(format_rupiah(m["harga"]), Fore.green),
            m["stok"] if m["stok"] > 0 else teks_warna("0 (Habis)", Fore.red),
            m["terjual"],
        ]
        for m in daftar
    ]
    tampilkan_tabel(["Kode", "Nama Waffle", "Kategori", "Harga", "Stok", "Terjual"], rows)

def cari_menu() -> None:
    data_menu = load_json(MENU_FILE)
    if not data_menu:
        print()
        cetak_error("Data menu masih kosong.")
        return

    mode = ask_select("Cari menu berdasarkan:", [("Kode Menu", "kode"), ("Nama Waffle", "nama"), ("Kategori", "kategori")])
    if not mode:
        return
    keyword = input_teks("Kata kunci pencarian: ")
    if keyword is None:
        return

    hasil = cari_by_field(data_menu, mode, keyword)
    tampilkan_menu(hasil, judul=f"Hasil Pencarian ({mode}: '{keyword}')")

def urutkan_menu() -> None:
    data_menu = load_json(MENU_FILE)
    if not data_menu:
        print()
        cetak_error("Data menu masih kosong.")
        return

    kriteria = ask_select(
        "Urutkan menu berdasarkan:",
        [("Harga", "harga"), ("Nama Waffle", "nama"), ("Stok", "stok"), ("Terjual", "terjual")],
    )
    if not kriteria:
        return
    arah = ask_select("Arah pengurutan:", [("Ascending (Terkecil / A-Z)", "asc"), ("Descending (Terbesar / Z-A)", "desc")])
    if not arah:
        return

    tampilkan_menu(urutkan_data(data_menu, kriteria, arah == "desc"), judul=f"Menu Terurut ({kriteria.upper()})")

def tambah_menu() -> None:
    data_menu = load_json(MENU_FILE)
    cetak_header("TAMBAH MENU WAFFLELICIOUS")
    kode_unik: set[str] = {str(m["kode"]).strip().upper() for m in data_menu}

    while True:
        kode_raw = input_teks("Kode Menu (contoh WF05): ")
        if kode_raw is None:
            return
        kode = kode_raw.strip().upper()
        if kode in kode_unik:
            cetak_error(f"Kode '{kode}' sudah terdaftar.")
            continue
        break

    nama_raw = input_teks("Nama Waffle: ")
    if nama_raw is None:
        return
    kategori = ask_select("Kategori:", [(k, k) for k in KATEGORI_WAFFLE])
    if not kategori:
        return
    harga = input_int("Harga (Rp): ", min_val=1000, allow_zero=False)
    if harga is None:
        return
    stok = input_int("Stok Awal: ", min_val=0, allow_zero=True)
    if stok is None:
        return

    nama_bersih = normalisasi_teks(nama_raw)
    data_menu.append(
        {"kode": kode, "nama": nama_bersih, "kategori": kategori, "harga": harga, "stok": stok, "terjual": 0}
    )
    if save_json(MENU_FILE, data_menu):
        cetak_sukses(f"Menu '{nama_bersih}' ({kode}) berhasil ditambahkan.")

def ubah_menu() -> None:
    data_menu = load_json(MENU_FILE)
    if not data_menu:
        print()
        cetak_error("Belum ada menu untuk diubah.")
        return

    tampilkan_menu(data_menu)
    kode_cari = input_teks("Kode Menu yang diubah: ")
    if kode_cari is None:
        return

    target = next((m for m in data_menu if m["kode"].upper() == kode_cari.strip().upper()), None)
    if not target:
        cetak_error(f"Kode '{kode_cari.upper()}' tidak ditemukan.")
        return

    nama_baru = input_teks(f"Nama baru [{target['nama']}] (Enter jika tetap): ", allow_empty=True)
    if nama_baru is None:
        return
    if nama_baru:
        target["nama"] = normalisasi_teks(nama_baru)

    if ask_select("Ubah harga?", [("Tidak", "no"), ("Ya", "yes")]) == "yes":
        harga_baru = input_int("Harga baru (Rp): ", min_val=1000, allow_zero=False)
        if harga_baru is not None:
            target["harga"] = harga_baru

    if ask_select("Ubah stok?", [("Tidak", "no"), ("Ya", "yes")]) == "yes":
        stok_baru = input_int("Stok baru: ", min_val=0, allow_zero=True)
        if stok_baru is not None:
            target["stok"] = stok_baru

    if save_json(MENU_FILE, data_menu):
        cetak_sukses("Data menu berhasil diperbarui.")


def hapus_menu() -> None:
    data_menu = load_json(MENU_FILE)
    if not data_menu:
        print()
        cetak_error("Belum ada menu untuk dihapus.")
        return

    tampilkan_menu(data_menu)
    kode_cari = input_teks("Kode Menu yang dihapus: ")
    if kode_cari is None:
        return

    sisa = [m for m in data_menu if m["kode"].upper() != kode_cari.strip().upper()]
    if len(sisa) == len(data_menu):
        cetak_error(f"Kode '{kode_cari.upper()}' tidak ditemukan.")
        return

    if ask_select(f"Hapus menu '{kode_cari.upper()}'?", [("Batal", "no"), ("Ya, Hapus", "yes")]) == "yes":
        if save_json(MENU_FILE, sisa):
            cetak_sukses("Menu berhasil dihapus.")
    else:
        cetak_info("Penghapusan dibatalkan.")


def ringkasan_menu_dan_stok() -> None:
    data_menu = load_json(MENU_FILE)
    cetak_header("RINGKASAN KATALOG & STOK WAFFLELICIOUS")
    if not data_menu:
        cetak_info("Belum ada data menu.")
        return

    terlaris = max(data_menu, key=lambda m: m["terjual"])
    rows = [
        ["Total Varian Waffle", len(data_menu)],
        ["Total Stok Tersedia", f"{sum(m['stok'] for m in data_menu)} porsi"],
        ["Total Porsi Terjual", f"{sum(m['terjual'] for m in data_menu)} porsi"],
        ["Estimasi Nilai Stok", teks_warna(format_rupiah(sum(m["harga"] * m["stok"] for m in data_menu)), Fore.green)],
        ["Waffle Terlaris", teks_warna(f"{terlaris['nama']} ({terlaris['terjual']} porsi)", Fore.yellow)],
    ]
    tampilkan_tabel(["Metrik", "Nilai"], rows)