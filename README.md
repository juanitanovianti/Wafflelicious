# 🧇 WAFFLELICIOUS - Sistem Kasir & Manajemen Toko Waffle (CLI)

**WAFFLELICIOUS** adalah aplikasi Point of Sale (POS) dan manajemen inventaris berbasis *Command Line Interface* (CLI) yang dibangun menggunakan Python. Aplikasi ini dirancang untuk memudahkan pengelolaan katalog menu waffle, pencatatan transaksi penjualan, perhitungan diskon otomatis, serta pencetakan struk belanja secara interaktif di terminal.

---

## ✨ Fitur Utama

### 🔐 Autentikasi & Hak Akses (Role-Based Access)
* **Login Multi-Role:** Mendukung login untuk **Admin** dan **User (Pelanggan)**.
* **Registrasi Pelanggan:** Pelanggan baru dapat mendaftarkan akun secara mandiri langsung dari menu utama.

### 🛠️ Panel Admin (`role: admin`)
1. **Kelola Menu Waffle (CRUD & Analisis):**
   * **Lihat Menu:** Menampilkan daftar menu lengkap dengan kode, kategori, harga, sisa stok, dan jumlah terjual.
   * **Tambah Menu:** Menambahkan varian waffle baru dengan validasi kode unik.
   * **Ubah Menu:** Memperbarui nama, harga, atau stok menu yang sudah ada.
   * **Hapus Menu:** Menghapus varian menu dari katalog dengan konfirmasi.
   * **Cari & Urutkan:** Pencarian berdasarkan kode, nama, atau kategori; serta pengurutan (*sorting*) berdasarkan harga, nama, stok, atau jumlah terjual (Ascending/Descending).
   * **Ringkasan Katalog & Stok:** Menampilkan total varian, total stok tersedia, total porsi terjual, estimasi nilai aset stok, dan menu terlaris.
2. **Kelola Struk & Transaksi:**
   * **Lihat Semua Struk:** Menampilkan riwayat seluruh transaksi yang tercatat.
   * **Cari Struk:** Mencari riwayat transaksi berdasarkan nama pelanggan dan mencetak ulang detail struknya.
   * **Urutkan Transaksi:** Mengurutkan riwayat transaksi berdasarkan tanggal, total pembayaran, atau nama pelanggan.
   * **Hapus Transaksi:** Menghapus data struk transaksi tertentu.
   * **Laporan Ringkasan Transaksi:** Menyajikan total transaksi, total porsi terjual, subtotal kotor, total diskon yang diberikan, pendapatan bersih, dan rata-rata nilai per struk.

### 🛒 Panel Pelanggan (`role: user`)
* **Lihat Daftar Menu:** Melihat katalog waffle yang tersedia beserta harga dan ketersediaan stok.
* **Pesan & Beli Waffle:** 
  * Sistem keranjang belanja (*cart*) dengan validasi stok *real-time*.
  * Perhitungan diskon otomatis berdasarkan total belanja.
  * Simulasi pembayaran dan perhitungan uang kembalian.
  * Pembuatan struk transaksi otomatis serta pembaruan stok dan jumlah terjual pada data menu.

---

## 🏷️ Aturan Diskon Otomatis

Sistem akan otomatis menghitung potongan harga berdasarkan **Subtotal Kotor** sebelum pembayaran:
* Belanja minimal **Rp 75.000** $\rightarrow$ Diskon **10%**
* Belanja minimal **Rp 50.000** $\rightarrow$ Diskon **5%**
* Belanja di bawah **Rp 50.000** $\rightarrow$ Tidak ada diskon (**0%**)

---

## 📁 Struktur Proyek

```text
wafflelicious/
├── main.py              # Entry point utama aplikasi & navigasi awal
├── auth.py              # Modul autentikasi (login & registrasi akun)
├── menu_admin.py        # Dashboard & navigasi fitur khusus Admin
├── menu_user.py         # Dashboard & navigasi fitur khusus Pelanggan
├── crud_menu.py         # Operasi CRUD, pencarian, sorting, & ringkasan menu
├── crud_transaksi.py    # Proses pemesanan, pembayaran, cetak struk, & laporan
├── utils.py             # Fungsi bantuan (I/O JSON, tabel, warna, input validation)
├── users.json           # Database akun pengguna (Admin & User)
├── menu_waffle.json     # Database katalog menu & stok waffle
├── transaksi.json       # Database riwayat struk & transaksi penjualan
└── README.md            # Dokumentasi proyek
```

---

## ⚙️ Prasyarat & Instalasi

Pastikan **Python 3.10+** sudah terpasang di sistem Anda (karena kode menggunakan *type hinting* modern seperti `list[dict]` dan `dict | None`).

1. **Clone atau unduh direktori proyek ini:**
   ```bash
   cd wafflelicious
   ```

2. **Instal pustaka (library) eksternal yang dibutuhkan:**
   Aplikasi ini menggunakan `colored`, `prettytable`, dan `inquirer` untuk tampilan terminal yang interaktif dan berwarna.
   ```bash
   pip install colored prettytable inquirer
   ```

---

## 🚀 Cara Menjalankan Aplikasi

Jalankan perintah berikut di terminal pada direktori utama proyek:

```bash
python main.py
```
*(Catatan: Jika file `users.json`, `menu_waffle.json`, atau `transaksi.json` belum ada, sistem akan otomatis membuatnya dengan data bawaan saat pertama kali dijalankan).*

---

## 🔑 Akun Bawaan (Default)

Anda dapat langsung mencoba aplikasi menggunakan akun yang sudah tersedia di dalam `users.json`:

| Role | Username | Password | Nama |
| :--- | :--- | :--- | :--- |
| **Admin** | `admin` | `123` | Admin Waffle |
| **User** | `lngshot` | `lngshot` | Woojin |
| **User** | `jiwoo` | `jiucantik` | Jiwoo |
| **User** | `stella` | `StellaJeruk` | Kim Dahyun |

---

## 🛠️ Teknologi yang Digunakan

* **Python 3.10+** – Bahasa pemrograman utama.
* **JSON** – Penyimpanan data lokal yang ringan dan mudah dibaca.
* **[`inquirer`](https://pypi.org/project/inquirer/)** – Navigasi menu pilihan interaktif menggunakan tombol panah keyboard.
* **[`prettytable`](https://pypi.org/project/prettytable/)** – Menampilkan data menu, struk, dan laporan dalam format tabel yang rapi.
* **[`colored`](https://pypi.org/project/colored/)** – Memberikan pewarnaan dan gaya teks pada antarmuka terminal.