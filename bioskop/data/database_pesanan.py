import sqlite3

# Menghubungkan ke database
conn = sqlite3.connect("data/bioskop.db")
conn.row_factory = sqlite3.Row

# Mengaktifkan foreign key
conn.execute("PRAGMA foreign_keys = ON")

# =================================
# MENGHAPUS TABEL PESANAN LAMA
# =================================

conn.execute("""
    DROP TABLE IF EXISTS pesanan
""")

print("Tabel pesanan lama berhasil dihapus.")

# =================================
# MEMBUAT TABEL PESANAN BARUp
# =================================

conn.execute("""
    CREATE TABLE pesanan (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        id_jadwal INTEGER NOT NULL,
        kursi TEXT NOT NULL,
        nama_pelanggan TEXT NOT NULL,
        jumlah_tiket INTEGER NOT NULL,
        waktu DATETIME DEFAULT CURRENT_TIMESTAMP,

        FOREIGN KEY (id_jadwal)
        REFERENCES jadwal(id_jadwal),

        UNIQUE (id_jadwal, kursi)
    )
""")

print("Tabel pesanan berhasil dibuat.")

# =================================
# DATA PESANAN
# =================================

data_pesanan = [
    (1, "E2", "Andi", 1),
    (1, "A5", "Budi", 1),
    (2, "B1", "Citra", 1),
    (2, "B2", "Dewi", 1),
    (3, "F8", "Eko", 1)
]

# =================================
# MEMASUKKAN DATA PESANAN
# =================================

with conn:
    conn.executemany("""
        INSERT INTO pesanan
        (id_jadwal, kursi, nama_pelanggan, jumlah_tiket)
        VALUES (?, ?, ?, ?)
    """, data_pesanan)

print("Data pesanan berhasil dimasukkan.")

# =================================
# MENAMPILKAN SELURUH PESANAN
# =================================

print("\n=== DAFTAR PESANAN BIOSKOP ===")

pesanan = conn.execute("""
    SELECT
        pesanan.id,
        pesanan.id_jadwal,
        pesanan.kursi,
        pesanan.nama_pelanggan,
        pesanan.jumlah_tiket,
        pesanan.waktu
    FROM pesanan
    ORDER BY pesanan.id
""")

for row in pesanan:
    print("--------------------------------")
    print("ID Pesanan     :", row["id"])
    print("ID Jadwal      :", row["id_jadwal"])
    print("Kursi          :", row["kursi"])
    print("Nama Pelanggan :", row["nama_pelanggan"])
    print("Jumlah Tiket   :", row["jumlah_tiket"])
    print("Waktu          :", row["waktu"])

print("--------------------------------")

# =================================
# MENUTUP KONEKSI DATABASE
# =================================

conn.close()

print("\nKoneksi database berhasil ditutup.")