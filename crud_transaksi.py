from datetime import datetime
from colored import Fore, Style
from crud_menu import tampilkan_menu
from utils import (
    ATURAN_DISKON,
    MENU_FILE,
    TRANSAKSI_FILE,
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

def hitung_pembayaran(items: list[dict]) -> dict:
    subtotal_kotor = sum(it["subtotal"] for it in items)
    persen = next((p for batas, p in ATURAN_DISKON if subtotal_kotor >= batas), 0)
    diskon = int(subtotal_kotor * persen / 100)
    return {
        "subtotal_kotor": subtotal_kotor,
        "persen": persen,
        "diskon": diskon,
        "total_bayar": subtotal_kotor - diskon,
    }

def cetak_struk(trx: dict) -> None:
    garis = teks_warna("=" * 52, Fore.yellow)
    kode_unik: set[str] = {it["kode"].upper() for it in trx["items"]}

    print(f"\n{garis}")
    print(teks_warna("WAFFLELICIOUS - STRUK TRANSAKSI".center(52), f"{Fore.yellow}{Style.bold}"))
    print(garis)
    print(f"No. Struk   : {teks_warna(trx['no_struk'].upper(), Fore.cyan)}")
    print(f"Tanggal     : {trx['tanggal']}")
    print(f"Pelanggan   : {trx['nama_pelanggan']} (@{trx['username']})")
    print(f"Varian Unik : {', '.join(sorted(kode_unik))}")
    print(teks_warna("-" * 52, Fore.yellow))

    rows = [
        [f"{it['nama']} [{it['kode'].upper()}]", it["jumlah"], format_rupiah(it["harga"]), format_rupiah(it["subtotal"])]
        for it in trx["items"]
    ]
    tampilkan_tabel(["Item", "Qty", "Harga", "Subtotal"], rows)

    print(f"Subtotal Kotor : {format_rupiah(trx['subtotal_kotor'])}")
    print(f"Diskon         : {teks_warna('-' + format_rupiah(trx['diskon']), Fore.magenta)}")
    print(teks_warna(f"TOTAL BAYAR    : {format_rupiah(trx['total_bayar'])}", f"{Fore.green}{Style.bold}"))
    print(f"Uang Bayar     : {format_rupiah(trx['uang_bayar'])}")
    print(f"Kembalian      : {teks_warna(format_rupiah(trx['kembalian']), Fore.cyan)}")
    print(garis)
    print(teks_warna("Terima kasih telah berbelanja di WAFFLELICIOUS!".center(52), Fore.yellow))
    print(garis)

def buat_pesanan(user: dict) -> None:
    data_menu = load_json(MENU_FILE)
    data_trx = load_json(TRANSAKSI_FILE)
    tersedia = [m for m in data_menu if m["stok"] > 0]

    if not tersedia:
        print()
        cetak_error("Maaf, stok semua waffle sedang habis.")
        return

    keranjang: list[dict] = []
    while True:
        tampilkan_menu(tersedia, judul="Menu Wafflelicious Tersedia")
        kode_pilih = input_teks("Kode Waffle (atau ketik 'SELESAI'): ")
        if kode_pilih is None:
            return

        if kode_pilih.upper() == "SELESAI":
            if not keranjang:
                cetak_error("Keranjang masih kosong.")
                return
            break

        item_menu = next((m for m in tersedia if m["kode"].upper() == kode_pilih.upper()), None)
        if not item_menu:
            cetak_error(f"Kode '{kode_pilih.upper()}' tidak ditemukan atau stok habis.")
            continue

        di_keranjang = sum(c["jumlah"] for c in keranjang if c["kode"] == item_menu["kode"])
        sisa_stok = item_menu["stok"] - di_keranjang
        if sisa_stok <= 0:
            cetak_error(f"Stok '{item_menu['nama']}' di keranjang sudah maksimal.")
            continue

        qty = input_int(f"Jumlah '{item_menu['nama']}' (maks {sisa_stok}): ", min_val=1, allow_zero=False)
        if qty is None:
            return
        if qty > sisa_stok:
            cetak_error(f"Melebihi stok tersedia ({sisa_stok}).")
            continue

        existing = next((c for c in keranjang if c["kode"] == item_menu["kode"]), None)
        if existing:
            existing["jumlah"] += qty
            existing["subtotal"] = existing["jumlah"] * existing["harga"]
        else:
            keranjang.append(
                {
                    "kode": item_menu["kode"],
                    "nama": item_menu["nama"],
                    "harga": item_menu["harga"],
                    "jumlah": qty,
                    "subtotal": qty * item_menu["harga"],
                }
            )

        cetak_sukses(f"{qty}x {item_menu['nama']} masuk ke keranjang.")
        if ask_select("Tambah waffle lain?", [("Ya", "yes"), ("Selesai & Bayar", "no")]) != "yes":
            break

    rincian = hitung_pembayaran(keranjang)
    print(teks_warna("\n--- RINGKASAN PESANAN ---", f"{Fore.cyan}{Style.bold}"))
    for c in keranjang:
        print(f"- {c['nama']} x{c['jumlah']} = {format_rupiah(c['subtotal'])}")
    print(f"Subtotal : {format_rupiah(rincian['subtotal_kotor'])} | Diskon ({rincian['persen']}%): -{format_rupiah(rincian['diskon'])}")
    print(teks_warna(f"Total    : {format_rupiah(rincian['total_bayar'])}", f"{Fore.green}{Style.bold}"))

    if ask_select("Proses pembayaran?", [("Ya, Bayar", "yes"), ("Batal", "no")]) != "yes":
        cetak_info("Pesanan dibatalkan.")
        return

    while True:
        uang_bayar = input_int(f"Uang bayar (min {format_rupiah(rincian['total_bayar'])}): ", min_val=0)
        if uang_bayar is None:
            return
        if uang_bayar < rincian["total_bayar"]:
            cetak_error("Uang bayar kurang.")
            continue
        break

    if user["role"] == "user":
        nama_pelanggan = normalisasi_teks(user["nama"])
    else:
        nama_in = input_teks("Nama Pelanggan di Struk (Enter = 'Pelanggan Umum'): ", allow_empty=True)
        if nama_in is None:
            return
        nama_pelanggan = normalisasi_teks(nama_in) if nama_in else "Pelanggan Umum"

    now = datetime.now()
    trx_baru: dict = {
        "no_struk": f"TRX-{now.strftime('%Y%m%d')}-{len(data_trx) + 1:04d}",
        "tanggal": now.strftime("%Y-%m-%d %H:%M:%S"),
        "username": user["username"],
        "nama_pelanggan": nama_pelanggan,
        "items": keranjang,
        "subtotal_kotor": rincian["subtotal_kotor"],
        "diskon": rincian["diskon"],
        "total_bayar": rincian["total_bayar"],
        "uang_bayar": uang_bayar,
        "kembalian": uang_bayar - rincian["total_bayar"],
    }

    for c in keranjang:
        for m in data_menu:
            if m["kode"] == c["kode"]:
                m["stok"] -= c["jumlah"]
                m["terjual"] += c["jumlah"]

    data_trx.append(trx_baru)
    if save_json(MENU_FILE, data_menu) and save_json(TRANSAKSI_FILE, data_trx):
        cetak_sukses("Transaksi berhasil!")
        cetak_struk(trx_baru)


def tampilkan_daftar_struk(daftar_trx: list[dict] | None = None, judul: str = "DAFTAR STRUK WAFFLELICIOUS") -> None:
    sumber = load_json(TRANSAKSI_FILE) if daftar_trx is None else daftar_trx
    cetak_header(judul)
    if not sumber:
        cetak_info("Belum ada struk transaksi.")
        return

    pelanggan_unik: set[str] = {str(t["nama_pelanggan"]).strip() for t in sumber}
    print(teks_warna(f"Total struk: {len(sumber)} | Pelanggan unik: {len(pelanggan_unik)}", Fore.magenta))

    rows = [
        [teks_warna(t["no_struk"], Fore.yellow), t["tanggal"], t["nama_pelanggan"], teks_warna(format_rupiah(t["total_bayar"]), Fore.green)]
        for t in sumber
    ]
    tampilkan_tabel(["No. Struk", "Tanggal", "Nama Pelanggan", "Total Bayar"], rows)


def cari_struk_berdasarkan_nama() -> None:
    sumber = load_json(TRANSAKSI_FILE)
    if not sumber:
        print()
        cetak_error("Belum ada data struk transaksi.")
        return

    nama_cari = input_teks("Masukkan Nama Pelanggan pada struk: ")
    if nama_cari is None:
        return

    hasil = cari_by_field(sumber, "nama_pelanggan", nama_cari)
    if not hasil:
        print()
        cetak_error(f"Struk atas nama '{nama_cari}' tidak ditemukan.")
        return

    tampilkan_daftar_struk(hasil, judul=f"Hasil Pencarian Struk '{nama_cari}'")
    opsi = [("Tutup", "NONE")] + [(f"{t['no_struk']} - {t['nama_pelanggan']}", t["no_struk"]) for t in hasil]
    pilih = ask_select("Cetak detail struk:", opsi)
    if pilih and pilih != "NONE":
        detail = next((t for t in hasil if t["no_struk"] == pilih), None)
        if detail:
            cetak_struk(detail)


def urutkan_transaksi() -> None:
    sumber = load_json(TRANSAKSI_FILE)
    if not sumber:
        print()
        cetak_error("Belum ada transaksi untuk diurutkan.")
        return

    kriteria = ask_select(
        "Urutkan struk berdasarkan:",
        [("Tanggal", "tanggal"), ("Total Pembayaran", "total_bayar"), ("Nama Pelanggan", "nama_pelanggan")],
    )
    if not kriteria:
        return
    arah = ask_select("Urutan:", [("Descending (Terbaru / Terbesar / Z-A)", "desc"), ("Ascending (Terlama / Terkecil / A-Z)", "asc")])
    if not arah:
        return

    tampilkan_daftar_struk(urutkan_data(sumber, kriteria, arah == "desc"), judul=f"Struk Terurut ({kriteria.upper()})")


def hapus_transaksi_admin() -> None:
    data_trx = load_json(TRANSAKSI_FILE)
    data_menu = load_json(MENU_FILE)
    if not data_trx:
        print()
        cetak_error("Belum ada data transaksi.")
        return

    tampilkan_daftar_struk(data_trx)
    no_struk = input_teks("No. Struk yang dihapus: ")
    if no_struk is None:
        return

    target = next((t for t in data_trx if t["no_struk"].upper() == no_struk.upper()), None)
    if not target:
        cetak_error(f"Struk '{no_struk.upper()}' tidak ditemukan.")
        return

    if ask_select(f"Hapus struk {target['no_struk']} & pulihkan stok?", [("Batal", "no"), ("Ya, Hapus", "yes")]) != "yes":
        cetak_info("Penghapusan struk dibatalkan.")
        return

    for it in target["items"]:
        for m in data_menu:
            if m["kode"] == it["kode"]:
                m["stok"] += it["jumlah"]
                m["terjual"] = max(0, m["terjual"] - it["jumlah"])

    sisa = [t for t in data_trx if t["no_struk"].upper() != no_struk.upper()]
    if save_json(MENU_FILE, data_menu) and save_json(TRANSAKSI_FILE, sisa):
        cetak_sukses(f"Struk {target['no_struk']} dihapus dan stok dipulihkan.")


def laporan_ringkasan_transaksi() -> None:
    sumber = load_json(TRANSAKSI_FILE)
    cetak_header("LAPORAN RINGKASAN TRANSAKSI WAFFLELICIOUS")
    if not sumber:
        cetak_info("Belum ada transaksi tercatat.")
        return

    jml_trx = len(sumber)
    total_bersih = sum(t["total_bayar"] for t in sumber)
    rows = [
        ["Jumlah Struk / Transaksi", jml_trx],
        ["Total Porsi Waffle", f"{sum(sum(i['jumlah'] for i in t['items']) for t in sumber)} porsi"],
        ["Total Subtotal Kotor", format_rupiah(sum(t["subtotal_kotor"] for t in sumber))],
        ["Total Diskon Diberikan", teks_warna(format_rupiah(sum(t["diskon"] for t in sumber)), Fore.magenta)],
        ["Total Pembayaran Bersih", teks_warna(format_rupiah(total_bersih), f"{Fore.green}{Style.bold}")],
        ["Rata-rata per Struk", teks_warna(format_rupiah(total_bersih / jml_trx), Fore.cyan)],
    ]
    tampilkan_tabel(["Ringkasan", "Nilai"], rows)