import sqlite3

conn = sqlite3.connect("data/bioskop.db") # file dibuat otomatis jika belum ada
conn.row_factory = sqlite3.Row # baris dapat diakses dengan nama kolom

# Mengaktifkan foreign key
conn.execute("PRAGMA foreign_keys = ON")

# Membuat tabel jadwal
conn.execute("""
    CREATE TABLE IF NOT EXISTS jadwal (
        id_jadwal INTEGER PRIMARY KEY AUTOINCREMENT,
        film_id INTEGER NOT NULL,
        studio TEXT NOT NULL,
        tanggal DATE NOT NULL,
        jam TIME NOT NULL,

        FOREIGN KEY (film_id)
        REFERENCES daftar_film(id)
    )
""")

# Data jadwal film
data_jadwal = [
    (1, "Studio 1", "2026-12-09", "13:00:00"),
    (2, "Studio 2", "2026-12-09", "15:00:00"),
    (3, "Studio 1", "2026-12-10", "18:00:00")
]

# Memasukkan data jadwal
with conn:
    conn.executemany("""
        INSERT INTO jadwal
        (film_id, studio, tanggal, jam)
        VALUES (?, ?, ?, ?)
    """, data_jadwal)

# Menampilkan seluruh jadwal film
print("\n=== DAFTAR JADWAL BIOSKOP ===")

jadwal = conn.execute("""
    SELECT
        jadwal.id_jadwal,
        daftar_film.judul,
        jadwal.studio,
        jadwal.tanggal,
        jadwal.jam
    FROM jadwal
    JOIN daftar_film
    ON jadwal.film_id = daftar_film.id
    ORDER BY jadwal.tanggal, jadwal.jam
""")

for row in jadwal:
    print("--------------------------------")
    print("ID Jadwal :", row["id_jadwal"])
    print("Film      :", row["judul"])
    print("Studio    :", row["studio"])
    print("Tanggal   :", row["tanggal"])
    print("Jam       :", row["jam"])

# Menutup koneksi database
conn.close()