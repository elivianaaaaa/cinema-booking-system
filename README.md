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

Aplikasi dibagi menjadi beberapa lapisan: **UI → Service → Repository → Database**. Class model menyimpan data dan aturan objek.

```
main.py                  titik masuk aplikasi
tes.py                   skrip uji alur pemesanan (database di memori)
bioskop/
├── exceptions.py        exception khusus aplikasi
├── models/              Film, Jadwal, Pesanan, Tiket
├── repository/          koneksi, skema, dan query database
├── services/            logika bisnis
├── ui/menu.py           menu dan tampilan terminal (berupa fungsi)
└── data/                skrip database tahap awal (tidak dipakai aplikasi)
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

```mermaid
classDiagram
    class Tiket {
        <<abstract>>
        +hitung_harga()
        +info()
    }
    Tiket <|-- TiketReguler
    Tiket <|-- TiketVIP
    Exception <|-- BioskopError
    BioskopError <|-- KursiSudahTerisiError
    BioskopError <|-- DataTidakDitemukanError

    Pesanan o-- Tiket : memiliki
    Film "1" -- "0..*" Jadwal : film_id
    Jadwal "1" -- "0..*" Pesanan : jadwal_id

    BioskopService o-- FilmRepository
    BioskopService o-- JadwalRepository
    BioskopService o-- PesananRepository
    FilmRepository ..> Film
    JadwalRepository ..> Jadwal
    PesananRepository ..> Pesanan
    BioskopService ..> Tiket : membuat
```

### Penerapan konsep OOP

- **Enkapsulasi:** `Film` dan `Pesanan` memakai `@property` dan setter untuk memvalidasi data.
- **Abstraksi:** `Tiket` adalah *abstract base class* dengan method abstrak.
- **Pewarisan:** `TiketReguler` dan `TiketVIP` mewarisi `Tiket`; exception khusus mewarisi `BioskopError`.
- **Polimorfisme:** `Pesanan.total_harga` memanggil `hitung_harga()` tanpa perlu tahu jenis tiketnya.
- **Dependency injection:** ketiga repository dibuat di `main.py` lalu diberikan ke `BioskopService`.

Atribut `Pesanan.jumlah_tiket` pada kode sebenarnya berisi objek `Tiket`, bukan jumlah. Satu pesanan mewakili satu kursi.

## (c) Struktur Basis Data

Database SQLite `cinebali.db` dibuat otomatis di folder tempat aplikasi dijalankan.

```mermaid
erDiagram
    film ||--o{ jadwal : memiliki
    jadwal ||--o{ pesanan : menerima
    film {
        INTEGER id PK
        TEXT judul
        INTEGER durasi
        TEXT genre
        INTEGER harga_dasar
    }
    jadwal {
        INTEGER id PK
        INTEGER film_id FK
        TEXT studio
        TEXT tanggal
        TEXT jam
    }
    pesanan {
        INTEGER id PK
        INTEGER jadwal_id FK
        TEXT kursi
        TEXT nama_pelanggan
        TEXT jenis_tiket
        INTEGER total_harga
        TEXT waktu
    }
```

Semua kolom bersifat `NOT NULL` (kecuali `id` yang otomatis terisi).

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

![Menu utama](docs/screenshots/01-menu-utama.png)

### 2. Menu Kelola Film

Submenu untuk data film.

![Menu Kelola Film](docs/screenshots/02-menu-film.png)

### 3. Tambah film

Mengisi judul, durasi, genre, dan harga dasar.

![Tambah film](docs/screenshots/03-tambah-film.png)

### 4. Lihat film

Menampilkan film dalam bentuk tabel.

![Lihat film](docs/screenshots/04-daftar-film.png)

### 5. Ubah film

Memilih film berdasarkan ID lalu mengisi data baru.

![Ubah film](docs/screenshots/05-ubah-film.png)

### 6. Hapus film

Menghapus film setelah konfirmasi.

![Hapus film](docs/screenshots/06-hapus-film.png)

### 7. Menu Kelola Jadwal

Submenu untuk jadwal tayang.

![Menu Kelola Jadwal](docs/screenshots/07-menu-jadwal.png)

### 8. Tambah jadwal

Format tanggal dan jam divalidasi.

![Tambah jadwal](docs/screenshots/08-tambah-jadwal.png)

### 9. Lihat jadwal

Diurutkan berdasarkan tanggal dan jam.

![Lihat jadwal](docs/screenshots/09-daftar-jadwal.png)

### 10. Ubah jadwal

Mengubah film, studio, tanggal, atau jam.

![Ubah jadwal](docs/screenshots/10-ubah-jadwal.png)

### 11. Hapus jadwal

Menghapus jadwal setelah konfirmasi.

![Hapus jadwal](docs/screenshots/11-hapus-jadwal.png)

### 12. Pesan tiket

Memilih satu atau beberapa kursi, jenis tiket, dan nama pemesan.

![Pesan tiket](docs/screenshots/12-pesan-tiket.png)

### 13. Validasi kursi terisi

Kursi terisi ditandai `XX` dan ditolak jika dipilih.

![Validasi kursi terisi](docs/screenshots/13-kursi-terisi.png)

### 14. Riwayat pesanan

Menampilkan kursi, pemesan, jenis, total, dan waktu.

![Riwayat pesanan](docs/screenshots/14-riwayat-pesanan.png)

### 15. Batalkan pesanan

Kursi yang dibatalkan tersedia kembali.

![Batalkan pesanan](docs/screenshots/15-batalkan-pesanan.png)

### 16. Perlindungan data film

Film yang memiliki jadwal tidak dapat dihapus.

![Perlindungan data film](docs/screenshots/16-hapus-film-ditolak.png)

### 17. Perlindungan data jadwal

Jadwal yang memiliki pesanan tidak dapat dihapus.

![Perlindungan data jadwal](docs/screenshots/17-hapus-jadwal-ditolak.png)

## (e) Pembagian Tugas Anggota

| Anggota | Akun GitHub / nama commit | Tugas |
|---|---|---|
| Nanda Pusvitha | Nanda Pusvitha | Kerangka awal proyek, skema database, layer repository, menu TUI, `main.py`, `tes.py`, validasi `Film`, serta penyesuaian daftar kursi dan total harga |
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

### Uji cepat

```bash
python tes.py
```

Keluaran yang diharapkan:

```
Ani A1 Tiket VIP 85000
```

## Keterbatasan

- Belum ada pemeriksaan jadwal bentrok pada studio dan waktu yang sama.
- Nama studio belum divalidasi, dan tanggal yang sudah lewat masih diterima.
- Belum ada login atau pembagian hak akses.
- Skrip di `bioskop/data/` memakai skema lama yang terpisah dari `cinebali.db` dan tidak diperlukan untuk menjalankan aplikasi.
