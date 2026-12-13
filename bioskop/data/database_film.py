import sqlite3

conn = sqlite3.connect("data/bioskop.db") # file dibuat otomatis jika belum ada
conn.row_factory = sqlite3.Row # baris dapat diakses dengan nama kolom

# Data film: (id, judul, durasi, genre, harga)
data = [
    (1, "Seporsi Mie Ayam Sebelum Mati", "120 Menit", "Drama", 60000),
    (2, "3726 MDPL", "120 Menit", "Petualangan", 60000),
    (3, "Your Name", "90 Menit", "Animasi", 60000)
]

# Membuat tabel daftar_film (dipakai jika database masih baru)
conn.execute("""
    CREATE TABLE IF NOT EXISTS daftar_film (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        judul TEXT NOT NULL,
        durasi TEXT NOT NULL,
        genre TEXT NOT NULL,
        harga INTEGER NOT NULL
    )
""")

# Jika tabel lama belum punya kolom genre, kolom ditambahkan langsung
# ke tabel yang sama (tanpa tabel baru dan tanpa nilai default)
kolom = [row["name"] for row in conn.execute("PRAGMA table_info(daftar_film)")]

if "genre" not in kolom:
    with conn:
        conn.execute("ALTER TABLE daftar_film ADD COLUMN genre TEXT")
    print("Kolom genre berhasil ditambahkan.")

# Memasukkan data ke tabel
# Jika id sudah ada, data lama diperbarui (genre ikut terisi)
with conn:
    conn.executemany("""
        INSERT INTO daftar_film
        (id, judul, durasi, genre, harga)
        VALUES (?, ?, ?, ?, ?)
        ON CONFLICT(id) DO UPDATE SET
            judul = excluded.judul,
            durasi = excluded.durasi,
            genre = excluded.genre,
            harga = excluded.harga
    """, data)

# Pastikan tidak ada film yang genre-nya masih kosong
kosong = conn.execute("""
    SELECT id, judul FROM daftar_film
    WHERE genre IS NULL OR TRIM(genre) = ''
""").fetchall()

if kosong:
    for film in kosong:
        print("Genre belum diisi untuk film:", film["id"], "-", film["judul"])
    conn.close()
    raise SystemExit("Isi genre film di atas pada daftar data, lalu jalankan lagi.")

# Trigger: genre wajib diisi saat tambah dan ubah film
conn.execute("""
    CREATE TRIGGER IF NOT EXISTS genre_wajib_saat_tambah
    BEFORE INSERT ON daftar_film
    WHEN NEW.genre IS NULL OR TRIM(NEW.genre) = ''
    BEGIN
        SELECT RAISE(ABORT, 'Genre wajib diisi');
    END
""")

conn.execute("""
    CREATE TRIGGER IF NOT EXISTS genre_wajib_saat_ubah
    BEFORE UPDATE ON daftar_film
    WHEN NEW.genre IS NULL OR TRIM(NEW.genre) = ''
    BEGIN
        SELECT RAISE(ABORT, 'Genre wajib diisi');
    END
""")

# Mengambil data film berdasarkan ID
kode = 1

baris = conn.execute(
    "SELECT * FROM daftar_film WHERE id = ?",
    (kode,)
).fetchone()

if baris:
    print("Judul:", baris["judul"])
    print("Durasi:", baris["durasi"])
    print("Genre:", baris["genre"])
    print("Harga:", baris["harga"])
else:
    print("Film tidak ditemukan")

# Menampilkan seluruh daftar film
print("\n=== DAFTAR FILM ===")

for film in conn.execute(
    "SELECT id, judul, genre FROM daftar_film ORDER BY id"
):
    print(film["id"], "-", film["judul"], f"({film['genre']})")

# Menutup koneksi database
conn.close()