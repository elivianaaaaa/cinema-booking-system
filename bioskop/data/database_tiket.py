import sqlite3

conn = sqlite3.connect("data/bioskop.db") # file dibuat otomatis jika belum ada
conn.row_factory = sqlite3.Row # baris dapat diakses dengan nama kolom

# Mengaktifkan foreign key
conn.execute("PRAGMA foreign_keys = ON")

# Membuat tabel tiket
conn.execute("""
    CREATE TABLE IF NOT EXISTS tiket (
        id_tiket INTEGER PRIMARY KEY AUTOINCREMENT,
        jadwal_id INTEGER NOT NULL,
        jenis_tiket TEXT NOT NULL CHECK (jenis_tiket IN ('Reguler', 'VIP')),
        nomor_kursi TEXT NOT NULL,
        harga INTEGER NOT NULL,

        FOREIGN KEY (jadwal_id)
        REFERENCES jadwal(id_jadwal),

        -- satu kursi tidak boleh dipesan dua kali pada jadwal yang sama
        UNIQUE (jadwal_id, nomor_kursi)
    )
""")

# Data tiket: (jadwal_id, jenis_tiket, nomor_kursi, harga)
data_tiket = [
    (1, "Reguler", "A1", 50000),
    (1, "VIP",     "B1", 75000),
    (2, "Reguler", "A2", 45000),
    (3, "VIP",     "C1", 80000)
]

# Memasukkan data tiket (hanya jika tabel masih kosong)
jumlah = conn.execute("SELECT COUNT(*) FROM tiket").fetchone()[0]

if jumlah == 0:
    with conn:
        conn.executemany("""
            INSERT INTO tiket
            (jadwal_id, jenis_tiket, nomor_kursi, harga)
            VALUES (?, ?, ?, ?)
        """, data_tiket)

# Menampilkan seluruh tiket
print("\n=== DAFTAR TIKET BIOSKOP ===")

daftar_tiket = conn.execute("""
    SELECT
        tiket.id_tiket,
        daftar_film.judul,
        jadwal.studio,
        jadwal.tanggal,
        jadwal.jam,
        tiket.jenis_tiket,
        tiket.nomor_kursi,
        tiket.harga
    FROM tiket
    JOIN jadwal
    ON tiket.jadwal_id = jadwal.id_jadwal
    JOIN daftar_film
    ON jadwal.film_id = daftar_film.id
    ORDER BY jadwal.tanggal, jadwal.jam, tiket.nomor_kursi
""")

for row in daftar_tiket:
    print("--------------------------------")
    print("ID Tiket  :", row["id_tiket"])
    print("Film      :", row["judul"])
    print("Studio    :", row["studio"])
    print("Tanggal   :", row["tanggal"])
    print("Jam       :", row["jam"])
    print("Jenis     :", row["jenis_tiket"])
    print("Kursi     :", row["nomor_kursi"])
    print("Harga     : Rp", row["harga"])

# Menutup koneksi database
conn.close()