# CineBali: Sistem Pemesanan Tiket Bioskop

Laporan proyek aplikasi pemesanan tiket bioskop berbasis terminal (TUI) dengan Python dan SQLite.

## (a) Deskripsi Aplikasi dan Studi Kasus

**Studi kasus.** Sebuah bioskop perlu mengelola data film, jadwal tayang, dan pemesanan tiket. Pencatatan manual berisiko membuat satu kursi terjual dua kali, harga tiket salah hitung, dan riwayat pesanan sulit ditelusuri.

**Solusi.** CineBali dipakai oleh petugas atau kasir untuk:

- mengelola film dan jadwal tayang;
- memesan tiket Reguler atau VIP dengan memilih kursi dari denah;
- melihat riwayat dan membatalkan pesanan.

**Aturan bisnis:**

- Setiap studio memiliki 40 kursi (baris A–E, nomor 1–8).
- Satu kursi hanya dapat dipesan sekali pada jadwal yang sama.
- Harga Reguler = harga dasar film. Harga VIP = harga dasar + Rp25.000.
- Film yang masih memiliki jadwal tidak dapat dihapus.
- Jadwal yang masih memiliki pesanan tidak dapat dihapus.

**Teknologi:** Python 3, SQLite (`sqlite3`), dan [Rich](https://github.com/Textualize/rich) untuk tampilan terminal.

## (b) Class, Tanggung Jawab, dan Hubungan Antar-Class

Aplikasi CineBali menggunakan arsitektur berlapis (**UI → Service → Repository → Database**) untuk memisahkan tampilan, logika bisnis, dan pengelolaan data. Setiap class memiliki tanggung jawab masing-masing sesuai fungsinya.

**Struktur direktori proyek:**

```text
cinema-booking-system/
├── main.py                  titik masuk aplikasi
├── tes.py                   pengujian alur pemesanan
├── requirements.txt         daftar dependensi
├── README.md                dokumentasi proyek
├── bioskop/
│   ├── exceptions.py        custom exception aplikasi
│   ├── models/              model Film, Jadwal, Pesanan, dan Tiket
│   ├── repository/          koneksi, skema, dan operasi database
│   ├── services/            logika bisnis aplikasi
│   ├── ui/
│   │   └── menu.py          tampilan dan navigasi terminal
│   └── data/                skrip database tahap awal (tidak digunakan)
└── assets/                  gambar dan dokumentasi visual
```

### Daftar class

| Class | Tanggung jawab |
|---|---|
| `Film` | Menyimpan data film serta memvalidasi judul, durasi, genre, dan harga dasar |
| `Jadwal` | Menyimpan film, studio, tanggal, dan jam tayang |
| `Pesanan` | Menyimpan jadwal, kursi, pelanggan, objek tiket, dan waktu pesan |
| `Tiket` (abstrak) | Kontrak untuk `hitung_harga()` dan `info()` |
| `TiketReguler` | Menghitung harga tiket reguler |
| `TiketVIP` | Menghitung harga VIP dengan biaya tambahan |
| `FilmRepository` | Membaca, menambah, mengubah, dan menghapus data film |
| `JadwalRepository` | Operasi data jadwal dan memeriksa apakah film memiliki jadwal |
| `PesananRepository` | Menyimpan, membaca, dan menghapus pesanan serta mencari kursi terisi |
| `BioskopService` | Menjalankan logika bisnis dan menghubungkan UI dengan repository |
| `BioskopError` | Exception dasar aplikasi |
| `KursiSudahTerisiError` | Kursi sudah dipesan |
| `DataTidakDitemukanError` | Data dengan ID tertentu tidak ada |

### Diagram class

Class diagram berikut menggambarkan struktur class Sistem Pemesanan Tiket Bioskop CineBali, hubungan antarclass, serta penerapan konsep OOP dan hierarki Custom Exception dalam sistem.

![Class Diagram CineBali](assets/class-diagram_cinebali.png)

## (c) Struktur Basis Data

Struktur basis data berikut menggambarkan rancangan database CineBali yang terdiri dari tiga tabel utama, yaitu film, jadwal, dan pesanan, beserta relasi antar tabel menggunakan Primary Key dan Foreign Key.

![Struktur Basis Data CineBali](assets/basis-data-cinebali.png)

| Tabel | Kolom | Batasan / keterangan |
|---|---|---|
| `film` | `id` | Primary key, auto increment |
| `film` | `durasi` | `CHECK (durasi > 0)`, dalam menit |
| `film` | `harga_dasar` | `CHECK (harga_dasar >= 0)` |
| `jadwal` | `film_id` | Foreign key ke `film.id` |
| `jadwal` | `tanggal`, `jam` | Teks berformat `YYYY-MM-DD` dan `HH:MM` |
| `pesanan` | `jadwal_id` | Foreign key ke `jadwal.id` |
| `pesanan` | `jenis_tiket` | `'Tiket Reguler'` atau `'Tiket VIP'` |
| `pesanan` | `total_harga` | `CHECK (total_harga >= 0)` |
| `pesanan` | `(jadwal_id, kursi)` | `UNIQUE`, mencegah kursi ganda |

Foreign key diaktifkan dengan `PRAGMA foreign_keys = ON`, dan query yang menerima data memakai parameter `?` untuk mencegah SQL injection.

## (d) Daftar Fitur dan Tangkapan Layar

Gambar berikut dirender dari keluaran terminal saat aplikasi dijalankan dengan data contoh. Warna dan font dapat berbeda di komputer Anda.

### 1. Menu utama

Pusat navigasi ke seluruh fitur.

![Menu utama](assets/menu-cinebali.png)

### 2. Menu Kelola Film

Submenu untuk data film.

![Menu Kelola Film](assets/kelola-film-cinebali.png)

### 3. Tambah film

Mengisi judul, durasi, genre, dan harga dasar.

![Tambah film](assets/tambah-film-cinebali.png)

### 4. Lihat film

Menampilkan film dalam bentuk tabel.

![Lihat film](assets/lihat-film-cinebali.png)

### 5. Ubah film

Memilih film berdasarkan ID lalu mengisi data baru.

![Ubah film](assets/ubah-film-cinebali.png)

### 6. Hapus film

Menghapus film setelah konfirmasi.

![Hapus film](assets/hapus-film-cinebali.png)

### 7. Menu Kelola Jadwal

Submenu untuk jadwal tayang.

![Menu Kelola Jadwal](assets/kelola-jadwal-cinebali.png)

### 8. Tambah jadwal

Format tanggal dan jam divalidasi.

![Tambah jadwal](assets/tambah-jadwal-cinebali.png)

### 9. Lihat jadwal

Diurutkan berdasarkan tanggal dan jam.

![Lihat jadwal](assets/lihat-jadwal-cinebali.png)

### 10. Ubah jadwal

Mengubah film, studio, tanggal, atau jam.

![Ubah jadwal](assets/ubah-jadwal-cinebali.png)

### 11. Hapus jadwal

Menghapus jadwal setelah konfirmasi.

![Hapus jadwal](assets/hapus-jadwal-cinebali.png)

### 12. Pesan tiket

Memilih satu atau beberapa kursi, jenis tiket, dan nama pemesan.

1. Pesanan Tiket Regular.

![Pesan tiket reguler ](assets/pesan-tiket-cinebali.png)

2. Pesanan tiket VIP.

![Pesan tiket vip ](assets/tiket-vip-cinebali.png)

### 13. Validasi kursi terisi

Kursi terisi ditandai `XX` dan ditolak jika dipilih.

![Validasi kursi terisi](assets/validasi-kursi-terisi.png)

### 14. Riwayat pesanan

Menampilkan kursi, pemesan, jenis, total, dan waktu.

![Riwayat pesanan](assets/riwayat-pesanan-tiketcinebali.png)

### 15. Batalkan pesanan

Kursi yang dibatalkan tersedia kembali.

![Batalkan pesanan](assets/batal-pesan-tiket.png)

### 16. Perlindungan data film

Film yang memiliki jadwal tidak dapat dihapus.

![Perlindungan data film](assets/perlindungan-data-film.png)

### 17. Perlindungan data jadwal

Jadwal yang memiliki pesanan tidak dapat dihapus.

![Perlindungan data jadwal](assets/perlindungan-data-jadwal.png)

## (e) Pembagian Tugas Anggota

| Anggota | Akun GitHub / nama commit | Tugas |
|---|---|---|
| Nanda Pusvitha | `nnanda-pt` | Kerangka awal proyek, skema database, layer repository, menu TUI, `main.py`, `tes.py`, validasi `Film`, serta penyesuaian daftar kursi dan total harga |
| Eliviana | `elivianaaaaa` | Inisialisasi repositori, skrip database awal (film, jadwal, pesanan, tiket), serta penyesuaian model `Film`, `Pesanan`, dan `BioskopService` |
| Ratna Sintya | `RatnaSintya12` | Implementasi awal model, exception, dan `BioskopService` |

## (f) Instalasi dan Cara Menjalankan

### Prasyarat

- Python 3.9 atau lebih baru (diuji dengan Python 3.12)
- Git

### Instalasi

```bash
git clone https://github.com/elivianaaaaa/cinema-booking-system.git
cd cinema-booking-system
python -m venv .venv
```

Aktifkan *virtual environment*:

```bash
# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (Command Prompt)
.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

Pasang dependensi:

```bash
pip install rich
```

### Menjalankan aplikasi

```bash
python main.py
```

Di macOS atau Linux, gunakan `python3` jika perintah `python` tidak tersedia.

### Alur pemakaian pertama

Database awalnya kosong, jadi ikuti urutan ini:

1. Pilih **1. Kelola Film**, lalu tambahkan film.
2. Pilih **2. Kelola Jadwal**, lalu tambahkan jadwal.
3. Pilih **3. Pesan Tiket**.
4. Cek hasilnya di **4. Riwayat Pesanan**.