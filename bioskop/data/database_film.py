import sqlite3

conn = sqlite3.connect("data/bioskop.db") # file dibuat otomatis jika belum ada
conn.row_factory = sqlite3.Row # baris dapat diakses dengan nama kolom

# Membuat tabel daftar_film
conn.execute("""
    CREATE TABLE IF NOT EXISTS daftar_film (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        judul TEXT NOT NULL,
        durasi TEXT NOT NULL,
        harga INTEGER NOT NULL
    )
""")

# Data film
data = [
    (1, "Seporsi Mie Ayam Sebelum Mati", "120 Menit", 60000),
    (2, "3726 MDPL", "120 Menit", 60000),
    (3, "Your Name", "90 Menit", 60000)
]

# Memasukkan data ke tabel
with conn:
    conn.executemany("""
        INSERT OR IGNORE INTO daftar_film
        (id, judul, durasi, harga)
        VALUES (?, ?, ?, ?)
    """, data)

# Mengambil data film berdasarkan ID
kode = 1

baris = conn.execute(
    "SELECT * FROM daftar_film WHERE id = ?",
    (kode,)
).fetchone()

if baris:
    print("Judul:", baris["judul"])
    print("Durasi:", baris["durasi"])
    print("Harga:", baris["harga"])
else:
    print("Film tidak ditemukan")

# Menampilkan seluruh daftar film
print("\n=== DAFTAR FILM ===")

for film in conn.execute(
    "SELECT id, judul FROM daftar_film ORDER BY id"
):
    print(film["id"], "-", film["judul"])

# Menutup koneksi database
conn.close()